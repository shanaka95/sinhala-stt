#!/bin/bash
# after_cpu_resume.sh: the AWS SSO token expired after SPEAK-ASR 2048/4096 finished (23 Dec 2026); this runs what after_cpu.sh and
# redo_speak_cold.sh had left: SPEAK-ASR rebuilt with the 4-token warm-up and its cold starts re-measured, SPEAK-ASR 10240 warm,
# the ONNX Runtime thread grid, and the two repeats. Waits until AWS credentials work again (aws sso login --profile shanaka).
cd "$(dirname "$0")"; export AWS_PROFILE=shanaka AWS_REGION=ap-south-1; R=207567790021.dkr.ecr.ap-south-1.amazonaws.com
O=../../eval/results/speed/lambda.jsonl; B(){ uv run -q --with boto3 python lambda_bench.py $O "$@" | tail -1; }
# check through boto3 (the benchmark's path): the CLI's cached keys can outlive the SSO token
ok(){ uv run -q --with boto3 python -c "import boto3; boto3.client('sts').get_caller_identity()" >/dev/null 2>&1; }
until ok; do sleep 60; done; echo credentials ok
python3 - <<'P'
import json; f = "../../eval/results/speed/lambda.jsonl"; R = [json.loads(l) for l in open(f, encoding="utf8")]; n = 0
for r in R:
    if r["function"] == "speak-asr-baseline" and r["kind"] == "cold" and (r.get("warmup_ms") or 0) > 10000:
        r["kind"] = "cold-superseded"; r["note"] = "warm-up decoded 3 s of noise in full (runaway ~35 s); re-measured with a 4-token warm-up"; n += 1
open(f, "w", encoding="utf8").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in R)); print("superseded", n)
P
C=$(mktemp -d); cp ../lambda_whisper/{Dockerfile,handler.py} $C/; cp -R ../../eval/cpu_models/speak_ct2 $C/model
docker build -q --platform linux/arm64 --provenance=false -t speak-asr-lambda $C >/dev/null && rm -rf $C
aws ecr get-login-password | docker login --username AWS --password-stdin $R >/dev/null 2>&1
docker tag speak-asr-lambda $R/sinhala-stt-lambda:speak && docker push -q $R/sinhala-stt-lambda:speak >/dev/null
aws lambda update-function-code --function-name speak-asr-baseline --image-uri $R/sinhala-stt-lambda:speak >/dev/null; aws lambda wait function-updated-v2 --function-name speak-asr-baseline
ok || exit 1
for M in 2048 4096 10240; do WARM=0 FUNCTION=speak-asr-baseline B 0 $M 5; done; echo speak cold done
FUNCTION=speak-asr-baseline B 0 10240 0
for L in 24 12; do for M in 2048 4096 10240; do Q=$(( M / 1769 ))
  ORT_THREADS=$Q B $L $M 0; ORT_SPIN=0 B $L $M 0; ORT_THREADS=$Q ORT_SPIN=0 B $L $M 0; echo grid $L $M done; done; done
for rep in 1 2; do for M in 2048 4096 10240; do B 24 $M 0; FUNCTION=sinhala-stt-24-x86 B 24 $M 0; B 12 $M 0; FUNCTION=speak-asr-baseline B 0 $M 0; done; done
echo RESUME_DONE
