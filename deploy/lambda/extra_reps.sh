#!/bin/bash
# extra_reps.sh (replaces the rest of rep_rest.sh): at 10 GB, 1 of 3 pinned passes ran uniformly ~2x slower for each of our models and SPEAK-ASR's one
# pinned pass was 3.6x slower than its default; each pass is one Lambda environment, so this adds environments: SPEAK-ASR pinned to 3 passes per memory,
# the 10 GB defaults to 3 passes for 24/12/SPEAK, and two more pinned 10 GB passes for ours. Default x86 and 2/4 GB defaults already have 2-3 passes.
cd "$(dirname "$0")"; export AWS_PROFILE=shanaka AWS_REGION=ap-south-1
O=../../eval/results/speed/lambda.jsonl; B(){ until ok; do sleep 60; done; uv run -q --with boto3 python lambda_bench.py $O "$@" | tail -1; }
ok(){ uv run -q --with boto3 python -c "import boto3; boto3.client('sts').get_caller_identity()" >/dev/null 2>&1; }
while pgrep -f lambda_bench.py >/dev/null; do sleep 30; done
B 12 10240 0; FUNCTION=speak-asr-baseline B 0 10240 0; echo default 10240 rep1 done
for rep in 1 2; do
  for M in 2048 4096 10240; do ORT_THREADS=$(( M / 1769 )) FUNCTION=speak-asr-baseline B 0 $M 0; done
  ORT_THREADS=5 ORT_SPIN=0 B 24 10240 0; ORT_THREADS=5 ORT_SPIN=0 B 12 10240 0; B 24 10240 0; B 12 10240 0; FUNCTION=speak-asr-baseline B 0 10240 0
  echo extra rep $rep done; done
echo EXTRA_DONE
