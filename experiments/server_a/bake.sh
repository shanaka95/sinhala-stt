cd /workspace/stt; . .venv/bin/activate; export HF_HOME=/workspace/stt/hf HF_HUB_OFFLINE=1 TRANSFORMERS_VERBOSITY=error USE_HUB_KERNELS=NO
for L in 12 8 24; do echo "=== layers $L"; python train.py --layers $L --steps 600 --eval 600 --sec 90 --out runs/b$L 2>&1 | grep --line-buffered -E '^(step|EVAL|params|TRAIN|OOM|Trace|.*Error)'; rm -rf runs/b$L/last; done; echo BAKEDONE
