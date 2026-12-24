#!/bin/bash
# after_threads.sh: the thread grid (after_cpu_resume.sh) showed ONNX Runtime's default (a spinning thread per visible core) stalls on Lambda's CPU quota
# below 10 GB (12-layer 4 GB: RTF 0.446 default vs 0.117 with 2 threads, no spinning). This repeats the pinned setting twice for ours and gives the
# SPEAK-ASR baseline the same pinned thread count (CTranslate2 cpu_threads; it has no spin switch), so both systems are compared tuned as well as at defaults.
cd "$(dirname "$0")"; export AWS_PROFILE=shanaka AWS_REGION=ap-south-1; R=207567790021.dkr.ecr.ap-south-1.amazonaws.com
O=../../eval/results/speed/lambda.jsonl; B(){ uv run -q --with boto3 python lambda_bench.py $O "$@" | tail -1; }
ok(){ uv run -q --with boto3 python -c "import boto3; boto3.client('sts').get_caller_identity()" >/dev/null 2>&1; }
until grep -q RESUME_DONE after_cpu_resume.log && ! pgrep -f after_cpu_resume.sh >/dev/null; do sleep 60; done
until ok; do sleep 60; done; echo credentials ok
C=$(mktemp -d); cp ../lambda_whisper/{Dockerfile,handler.py} $C/; cp -R ../../eval/cpu_models/speak_ct2 $C/model
docker build -q --platform linux/arm64 --provenance=false -t speak-asr-lambda $C >/dev/null && rm -rf $C
aws ecr get-login-password | docker login --username AWS --password-stdin $R >/dev/null 2>&1
docker tag speak-asr-lambda $R/sinhala-stt-lambda:speak && docker push -q $R/sinhala-stt-lambda:speak >/dev/null
aws lambda update-function-code --function-name speak-asr-baseline --image-uri $R/sinhala-stt-lambda:speak >/dev/null; aws lambda wait function-updated-v2 --function-name speak-asr-baseline
echo speak image updated
for M in 2048 4096 10240; do Q=$(( M / 1769 ))
  for rep in 1 2; do ORT_THREADS=$Q ORT_SPIN=0 B 24 $M 0; ORT_THREADS=$Q ORT_SPIN=0 B 12 $M 0; done
  ORT_THREADS=$Q FUNCTION=speak-asr-baseline B 0 $M 0; echo pinned $M done; done
echo THREADS_DONE
