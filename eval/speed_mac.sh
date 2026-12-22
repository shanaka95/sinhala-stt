#!/bin/bash
# speed_mac.sh: Mac timing after the Qwen public-split run ends: our int8 builds (5 repeats), then Qwen3-ASR on SiWild (3 repeats).
cd "$(dirname "$0")"
while pgrep -f "[r]un_qwen.py" >/dev/null; do sleep 60; done
uv run -q --with onnxruntime --with librosa --with pyctcdecode --with kenlm python speed_cpu.py results/speed_cpu.json
for r in 1 2 3; do qwen/.venv/bin/python qwen/run_qwen.py ytnoisy/manifest.jsonl results/speed_qwen_rep$r.json qwen3-si-8bit > qwen/speed$r.log 2>&1; done
echo SPEED_MAC_DONE
