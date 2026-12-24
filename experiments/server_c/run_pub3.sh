#!/bin/bash
# run_pub3.sh: omniASR-LLM-300M on the public splits (skipped by run_pub2.sh for disk space).
# Each is downloaded, scored, then deleted, because the server disk is nearly full.
cd /workspace/stt; export HF_HOME=/workspace/.hf_home USE_HUB_KERNELS=NO HF_HUB_OFFLINE=0 TRANSFORMERS_VERBOSITY=error; PY=/workspace/tts/env/bin/python

M=pub/manifest.jsonl; O=results_pub.json
b(){ free=$(df --output=avail -BG /workspace | tail -1 | tr -dc 0-9)
     if [ "$free" -lt "$1" ]; then echo ">> SKIP $3 (only ${free}G free)"; return; fi; shift
     echo ">> $*"; MANIFEST=$M RESULTS=$O $PY bench.py "$@" 2>&1 | grep -E "^##|^   |Error|Traceback"
     rm -rf "$HF_HOME/hub/models--${2//\//--}"; }
b 6 omni_llm hf-audio/omniasr-llm-300m-v2
echo PUB3_DONE
