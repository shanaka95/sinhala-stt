#!/bin/bash
# redo_speak_cold.sh: the first SPEAK-ASR image warmed up by decoding 3 s of noise in full, which ran away for ~35 s and inflated its cold starts.
# After after_cpu.sh: mark those cold rows superseded (kind cold-superseded), rebuild with a 4-token warm-up, and take 5 cold starts per memory size.
cd "$(dirname "$0")"; export AWS_PROFILE=shanaka AWS_REGION=ap-south-1; R=207567790021.dkr.ecr.ap-south-1.amazonaws.com; O=../../eval/results/speed/lambda.jsonl
until grep -q AFTER_CPU_DONE after_cpu.log; do sleep 120; done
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
for M in 2048 4096 10240; do WARM=0 FUNCTION=speak-asr-baseline uv run -q --with boto3 python lambda_bench.py $O 0 $M 5 | tail -1; done
echo REDO_DONE
