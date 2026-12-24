#!/bin/bash
# run_pub.sh: every system on the full public Sinhala test splits (pub/manifest.jsonl). Starts after run_exp.sh so at most two GPU jobs share the card.
cd /workspace/stt; export HF_HOME=/workspace/.hf_home USE_HUB_KERNELS=NO HF_HUB_OFFLINE=1 TRANSFORMERS_VERBOSITY=error; PY=/workspace/tts/env/bin/python
while pgrep -f "[r]un_exp.sh" >/dev/null; do sleep 60; done
M=pub/manifest.jsonl; O=results_pub.json
b(){ echo ">> $*"; MANIFEST=$M RESULTS=$O $PY bench.py "$@" 2>&1 | grep -E "^##|^   |Error|Traceback"; }
b own runs/t2best own-t2
b own runs/teacher24full own-teacher24
b omni_ctc hf-audio/omniasr-ctc-300m-v2
b ctc janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k
b ctc TriLinSL/w2v-bert-2.0-sinhala-30h
b whisper_lora SPEAK-ASR/whisper-si-exp-10-medium-all SPEAK-ASR/whisper-si-exp-10-medium-all openai/whisper-medium
b whisper kasunw/whisper-large-v3-sinhala
echo ">> LM"; $PY bench_lm.py $M results_lm_pub.json 2>&1 | grep -E "LM|Error|Traceback"
b own_int8 runs/si12int8 own-s12-int8-cpu
echo PUB_DONE
