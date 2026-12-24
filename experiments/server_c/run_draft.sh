#!/bin/bash
cd /workspace/stt; export HF_HOME=/workspace/.hf_home USE_HUB_KERNELS=NO PY=/workspace/tts/env/bin/python
MANIFEST=ytnoisy/draft_manifest.jsonl RESULTS=results_draft.json $PY bench.py whisper_lora SPEAK-ASR/whisper-si-exp-10-medium-all draft openai/whisper-medium 2>&1 | grep -E "^##|Error|Traceback"
MANIFEST=indep/manifest.jsonl RESULTS=results_indep.json $PY bench.py own runs/teacher24full own-teacher24 2>&1 | grep -E "^##|^   |Error|Traceback"
echo DRAFT_DONE
