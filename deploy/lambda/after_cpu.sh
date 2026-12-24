#!/bin/bash
# after_cpu.sh: once the Mac CPU timing is finished (Docker and network work would disturb it):
# 1. rebuild our three functions with the handler that can set ONNX Runtime threads / spinning (defaults unchanged when unset);
# 2. build and deploy the SPEAK-ASR baseline (faster-whisper int8) and take its cold starts;
# 3. thread grid: Lambda grants 1 vCPU per 1,769 MB but shows more cores, so compare ONNX Runtime's default (one spinning thread per shown core)
#    with threads = quota, spinning off, and both;
# 4. repeat every default configuration twice more (warm passes; cold starts are already 5 per configuration).
cd "$(dirname "$0")"; export AWS_PROFILE=shanaka AWS_REGION=ap-south-1; R=207567790021.dkr.ecr.ap-south-1.amazonaws.com
until grep -q CPU_OTHERS_DONE ../../eval/speed_cpu_others.log 2>/dev/null; do sleep 60; done   # SKIP_OURS=1 resumes after step 1
aws ecr get-login-password | docker login --username AWS --password-stdin $R >/dev/null 2>&1
[ -n "$SKIP_OURS" ] || for spec in "24 arm64 24 sinhala-stt-24" "12 arm64 12 sinhala-stt-12" "24 x86_64 24-x86 sinhala-stt-24-x86"; do set -- $spec
  P=$([ $2 = arm64 ] && echo linux/arm64 || echo linux/amd64)
  (cd ../.. && docker build -q --platform $P --provenance=false -f deploy/lambda/Dockerfile --build-arg ARCH=$2 --build-arg LAYERS=$1 -t sinhala-stt-lambda:$3 . >/dev/null)
  docker tag sinhala-stt-lambda:$3 $R/sinhala-stt-lambda:$3 && docker push -q $R/sinhala-stt-lambda:$3 >/dev/null
  aws lambda update-function-code --function-name $4 --image-uri $R/sinhala-stt-lambda:$3 >/dev/null; aws lambda wait function-updated-v2 --function-name $4; echo rebuilt $4
done
C=$(mktemp -d); cp ../lambda_whisper/{Dockerfile,handler.py} $C/; cp -R ../../eval/cpu_models/speak_ct2 $C/model
docker build -q --platform linux/arm64 --provenance=false -t speak-asr-lambda $C >/dev/null && rm -rf $C
docker tag speak-asr-lambda $R/sinhala-stt-lambda:speak && docker push -q $R/sinhala-stt-lambda:speak >/dev/null
aws lambda create-function --function-name speak-asr-baseline --package-type Image --code ImageUri=$R/sinhala-stt-lambda:speak --role arn:aws:iam::207567790021:role/sinhala-stt-lambda-role \
  --architectures arm64 --memory-size 4096 --timeout 300 --tags project=sinhala-stt-paper >/dev/null; aws lambda wait function-active-v2 --function-name speak-asr-baseline; echo created speak-asr-baseline
O=../../eval/results/speed/lambda.jsonl; B(){ uv run -q --with boto3 python lambda_bench.py $O "$@" | tail -1; }
for M in 2048 4096 10240; do FUNCTION=speak-asr-baseline B 0 $M 5; done
for L in 24 12; do for M in 2048 4096 10240; do Q=$(( M / 1769 ))
  ORT_THREADS=$Q B $L $M 0; ORT_SPIN=0 B $L $M 0; ORT_THREADS=$Q ORT_SPIN=0 B $L $M 0; echo grid $L $M done; done; done
for rep in 1 2; do for M in 2048 4096 10240; do B 24 $M 0; FUNCTION=sinhala-stt-24-x86 B 24 $M 0; B 12 $M 0; FUNCTION=speak-asr-baseline B 0 $M 0; done; done
echo AFTER_CPU_DONE
