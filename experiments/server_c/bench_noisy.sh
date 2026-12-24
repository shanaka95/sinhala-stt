#!/bin/bash
# bench_noisy.sh: current models on the six damaged copies of the test set (results_noisy.json)
cd /workspace/stt; export HF_HOME=/workspace/.hf_home PYTHONUTF8=1 MANIFEST=testset/manifest_noisy.jsonl RESULTS=results_noisy.json TRANSFORMERS_VERBOSITY=error; P=/workspace/tts/env/bin/python
run(){ echo ">> $*"; $P bench.py "$@" 2>&1 | grep -v "Loading\|Warning" | tail -9; }
run own runs/teacher24/best own-teacher24
run own_int8 runs/si12int8 own-si12-int8-cpu
run whisper_lora SPEAK-ASR/whisper-si-exp-10-medium-all
echo BENCHDONE
