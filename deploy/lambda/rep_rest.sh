#!/bin/bash
# rep_rest.sh: the SSO token expired during after_cpu_resume.sh's repeats (23 Dec 2026, ~20:10), after repeat 1 had finished 2048 and 4096.
# This reruns what failed (repeat 1 at 10240, all of repeat 2, default settings) after after_threads.sh, so the pinned runs come first.
cd "$(dirname "$0")"; export AWS_PROFILE=shanaka AWS_REGION=ap-south-1
O=../../eval/results/speed/lambda.jsonl; B(){ uv run -q --with boto3 python lambda_bench.py $O "$@" | tail -1; }
ok(){ uv run -q --with boto3 python -c "import boto3; boto3.client('sts').get_caller_identity()" >/dev/null 2>&1; }
until grep -q THREADS_DONE after_threads.log && ! pgrep -f after_threads.sh >/dev/null; do sleep 60; done
run(){ until ok; do sleep 60; done; B 24 $1 0; FUNCTION=sinhala-stt-24-x86 B 24 $1 0; B 12 $1 0; FUNCTION=speak-asr-baseline B 0 $1 0; echo rep $2 $1 done; }
run 10240 1; for M in 2048 4096 10240; do run $M 2; done
echo REP_DONE
