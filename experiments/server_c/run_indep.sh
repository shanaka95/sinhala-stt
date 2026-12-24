#!/bin/bash
# go/no-go: ours + base model first, then the other baselines, on the independent sets (bank, svab); ours also on the old held-out sets
cd /workspace/stt; export HF_HOME=/workspace/.hf_home USE_HUB_KERNELS=NO PY=/workspace/tts/env/bin/python
run(){ MANIFEST=$1 RESULTS=$2 $PY bench.py ${@:3} 2>&1 | grep -E "^##|^   |Error|Traceback" ; }
I=indep/manifest.jsonl; R=results_indep.json
run $I $R own runs/t2best own-t2
run $I $R omni_ctc hf-audio/omniasr-ctc-300m-v2
run $I $R own runs/teacher24 own-teacher24
run testset/manifest.jsonl results_c.json own runs/t2best own-t2
run testset/manifest_noisy.jsonl results_noisy.json own runs/t2best own-t2
for m in "whisper_lora SPEAK-ASR/whisper-si-exp-10-medium-all x openai/whisper-medium" "omni_ctc hf-audio/omniasr-ctc-1b-v2" "omni_llm hf-audio/omniasr-llm-300m-v2" "whisper kasunw/whisper-large-v3-sinhala" "ctc TriLinSL/w2v-bert-2.0-sinhala-30h" "whisper SinhaSpeech/whisper-small-sinhala-run12-best" "ctc janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k" "whisper heymeowcat/whisper-small-sinhala" "whisper Lingalingeswaran/whisper-small-sinhala"; do
  set -- $m; [ "$1" = whisper_lora ] && run $I $R $1 $2 $2 $4 || run $I $R $1 $2
done
echo INDEP_DONE
