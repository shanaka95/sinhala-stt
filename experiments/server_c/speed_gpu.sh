#!/bin/bash
# speed_gpu.sh: GPU timing on an otherwise idle card, after all training/scoring jobs. SiWild (82 clips), 3 repeats per system; bench.py warms up first and synchronises CUDA around each clip.
cd /workspace/stt; export HF_HOME=/workspace/.hf_home USE_HUB_KERNELS=NO HF_HUB_OFFLINE=1 TRANSFORMERS_VERBOSITY=error SPEED=1; PY=/workspace/tts/env/bin/python
while pgrep -f "[r]un_pub.sh|[r]un_seeds.sh|[t]rain.py" >/dev/null; do sleep 60; done
nvidia-smi --query-gpu=name,driver_version,utilization.gpu,memory.used --format=csv > speed_env.txt; $PY -c "import torch,transformers,sys;print(sys.version,torch.__version__,transformers.__version__)" >> speed_env.txt; nproc >> speed_env.txt
for rep in 1 2 3; do
  b(){ MANIFEST=ytnoisy/manifest.jsonl RESULTS=speed_rep$rep.json $PY bench.py "$@" 2>&1 | grep -E "^##|Error|Traceback"; }
  b own runs/t2best own-t2
  b omni_ctc hf-audio/omniasr-ctc-300m-v2
  b ctc janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k
  b ctc TriLinSL/w2v-bert-2.0-sinhala-30h
  b whisper_lora SPEAK-ASR/whisper-si-exp-10-medium-all SPEAK-ASR/whisper-si-exp-10-medium-all openai/whisper-medium
  b whisper kasunw/whisper-large-v3-sinhala
done
echo SPEED_DONE
