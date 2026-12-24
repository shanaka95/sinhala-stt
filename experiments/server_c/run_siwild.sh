#!/bin/bash
cd /workspace/stt; export HF_HOME=/workspace/.hf_home USE_HUB_KERNELS=NO HF_HUB_OFFLINE=1; PY=/workspace/tts/env/bin/python
run(){ MANIFEST=ytnoisy/manifest.jsonl RESULTS=results_siwild.json $PY bench.py "$@" 2>&1 | grep -E "^##|^   |Error|Traceback" ; }
run own runs/t2best own-t2
run own runs/teacher24full own-teacher24
run omni_ctc hf-audio/omniasr-ctc-300m-v2
run omni_ctc hf-audio/omniasr-ctc-1b-v2
run omni_llm hf-audio/omniasr-llm-300m-v2
run whisper_lora SPEAK-ASR/whisper-si-exp-10-medium-all SPEAK-ASR/whisper-si-exp-10-medium-all openai/whisper-medium
run whisper kasunw/whisper-large-v3-sinhala
run ctc TriLinSL/w2v-bert-2.0-sinhala-30h
run whisper SinhaSpeech/whisper-small-sinhala-run12-best
run ctc janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k
run whisper heymeowcat/whisper-small-sinhala
run whisper Lingalingeswaran/whisper-small-sinhala
echo SIWILD_DONE
