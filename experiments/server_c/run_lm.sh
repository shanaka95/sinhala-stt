#!/bin/bash
cd /workspace/stt; export HF_HOME=/workspace/.hf_home USE_HUB_KERNELS=NO HF_HUB_OFFLINE=1; PY=/workspace/tts/env/bin/python
while pgrep -f "[r]un_siwild.sh" >/dev/null; do sleep 30; done
$PY bench_lm.py indep/manifest.jsonl results_lm_indep.json 2>&1 | grep -vE "Warning|warn|^\s*$" | tail -8
$PY bench_lm.py ytnoisy/manifest.jsonl results_lm_siwild.json 2>&1 | grep -vE "Warning|warn|^\s*$" | tail -8
echo LM_DONE
