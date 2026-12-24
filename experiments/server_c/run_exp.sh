#!/bin/bash
# run_exp.sh: extra experiments (determinism, beam search, 12-layer, LM weight grid, held-out noise curve). Each writes its own results_*.json.
cd /workspace/stt; export HF_HOME=/workspace/.hf_home USE_HUB_KERNELS=NO HF_HUB_OFFLINE=1 TRANSFORMERS_VERBOSITY=error; PY=/workspace/tts/env/bin/python
cat indep/manifest.jsonl ytnoisy/manifest.jsonl > both.jsonl
b(){ out=$1; man=$2; shift 2; echo ">> $out $*"; MANIFEST=$man RESULTS=$out $PY bench.py "$@" 2>&1 | grep -E "^##|^   |Error|Traceback" ; }
l(){ out=$1; man=$2; shift 2; echo ">> LM $out $GRID $MODELS"; $PY bench_lm.py $man $out 2>&1 | grep -E "LM|Error|Traceback" ; }
b results_det.json ytnoisy/manifest.jsonl own runs/t2best own-t2-rerun
BEAMS=5 b results_beam.json both.jsonl whisper_lora SPEAK-ASR/whisper-si-exp-10-medium-all SPEAK-ASR-beam5 openai/whisper-medium
BEAMS=5 b results_beam.json both.jsonl whisper kasunw/whisper-large-v3-sinhala kasunw-beam5
b results_s12.json both.jsonl own_int8 runs/si12int8 own-s12-int8-cpu
GRID="0.3,0 0.3,0.5 0.3,1 0.3,2 0.5,0 0.5,0.5 0.5,1 0.5,2 0.7,0 0.7,0.5 0.7,1 0.7,2 1,0 1,0.5 1,1 1,2" l results_grid.json both.jsonl
while [ ! -s curve/manifest.jsonl ]; do sleep 30; done
C=curve/manifest.jsonl
b results_curve.json $C own runs/t2best own-t2
b results_curve.json $C own runs/teacher24full own-teacher24
b results_curve.json $C omni_ctc hf-audio/omniasr-ctc-300m-v2
b results_curve.json $C ctc janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k
b results_curve.json $C ctc TriLinSL/w2v-bert-2.0-sinhala-30h
b results_curve.json $C whisper_lora SPEAK-ASR/whisper-si-exp-10-medium-all SPEAK-ASR/whisper-si-exp-10-medium-all openai/whisper-medium
l results_lm_curve.json $C
echo EXP_DONE
