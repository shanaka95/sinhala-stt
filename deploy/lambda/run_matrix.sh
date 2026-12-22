#!/bin/bash
# run_matrix.sh: the Lambda benchmark matrix behind the paper's deployment table. Output: eval/results/speed/lambda.jsonl
cd "$(dirname "$0")"; O=../../eval/results/speed/lambda.jsonl; export AWS_PROFILE=shanaka
B(){ uv run -q --with boto3 python lambda_bench.py $O "$@"; }
for M in 2048 4096 10240; do B 24 $M 5; FUNCTION=sinhala-stt-24-x86 B 24 $M 5; B 12 $M 5; done
B 24 4096 0 20       # 20 simultaneous requests from cold, then warm
echo MATRIX_DONE
