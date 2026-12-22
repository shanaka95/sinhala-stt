#!/bin/bash
# run_pub2.sh: the five public models that run_pub.sh skipped (not cached on the server) on the full public splits.
# Each is downloaded, scored, then deleted, because the server disk is nearly full.
cd /workspace/stt; export HF_HOME=/workspace/.hf_home USE_HUB_KERNELS=NO HF_HUB_OFFLINE=0 TRANSFORMERS_VERBOSITY=error; PY=/workspace/tts/env/bin/python
while pgrep -f "[r]un_pub.sh" >/dev/null; do sleep 60; done
M=pub/manifest.jsonl; O=results_pub.json
b(){ free=$(df --output=avail -BG /workspace | tail -1 | tr -dc 0-9)
     if [ "$free" -lt "$1" ]; then echo ">> SKIP $3 (only ${free}G free)"; return; fi; shift
     echo ">> $*"; MANIFEST=$M RESULTS=$O $PY bench.py "$@" 2>&1 | grep -E "^##|^   |Error|Traceback"
     rm -rf "$HF_HOME/hub/models--${2//\//--}"; }
b 3 whisper SinhaSpeech/whisper-small-sinhala-run12-best SinhaSpeech/whisper-small-sinhala-run12-best openai/whisper-small
b 3 whisper heymeowcat/whisper-small-sinhala heymeowcat/whisper-small-sinhala openai/whisper-small
b 3 whisper Lingalingeswaran/whisper-small-sinhala Lingalingeswaran/whisper-small-sinhala openai/whisper-small
b 6 omni_ctc hf-audio/omniasr-ctc-1b-v2
b 6 omni_llm hf-audio/omniasr-llm-300m-v2
echo PUB2_DONE
