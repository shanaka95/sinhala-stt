#!/bin/bash
# speed_cpu_others.sh (needs the int8 builds from prep_cpu_variants.py; first run needs Hub access for processors): Apple M3 CPU timing of the baselines on SiWild (82 clips), one system at a time; ours (int8) is in speed_cpu.json, Qwen3 (MLX) in speed_qwen_rep*.json.
cd "$(dirname "$0")"; O=results/speed/cpu_others.json
R(){ uv run -q --with torch --with "transformers>=5" --with peft --with faster-whisper --with onnxruntime==1.32.0 --with librosa python speed_cpu_others.py $O "$@" 2>&1 | grep -E "RTF|Error|Traceback"; }
R "SPEAK-ASR, faster-whisper int8" ct2 cpu_models/speak_ct2
R "janiduchamika, ONNX int8" onnx_ctc cpu_models/janidu_onnx
R "kasunw, faster-whisper int8" ct2 cpu_models/kasunw_ct2
R "SPEAK-ASR, PyTorch fp32" whisper_lora SPEAK-ASR/whisper-si-exp-10-medium-all openai/whisper-medium
R "janiduchamika, PyTorch fp32" torch_ctc janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k
R "TriLinSL, PyTorch fp32" torch_ctc TriLinSL/w2v-bert-2.0-sinhala-30h
R "omniASR-CTC-300M (base), PyTorch fp32" omni_ctc hf-audio/omniasr-ctc-300m-v2
R "omniASR-CTC-1B, PyTorch fp32" omni_ctc hf-audio/omniasr-ctc-1b-v2
R "kasunw, PyTorch fp32" whisper kasunw/whisper-large-v3-sinhala openai/whisper-large-v3
R "Ours 24-layer, PyTorch fp32" ours_torch ../latest hf-audio/omniasr-ctc-300m-v2
uv run -q --with rapidfuzz --with cmudict python score_cpu_others.py   # CER of every run, to compare with its GPU run
echo CPU_OTHERS_DONE
