# stage 1: fine-tune all 24 layers; stage 2: prune to 12 + distil; stage 3: score on the test sets, export int8. Re-running it resumes.
cd /workspace/stt; . .venv/bin/activate; export HF_HOME=/workspace/stt/hf HF_HUB_OFFLINE=1 TRANSFORMERS_VERBOSITY=error USE_HUB_KERNELS=NO HF_HUB_DISABLE_PROGRESS_BARS=1
T=runs/teacher24; S=runs/si12
try(){ for i in 1 2 3 4 5 6; do "$@" && return 0; echo "RESTART $i"; sleep 60; done; echo "FAILED $*"; exit 1; }
[ -f $T/keep.json ] || { try python train.py --layers 24 --steps ${T_STEPS:-5000} --eval ${T_EVAL:-500} --lr 7e-5 --sec 45 --accum 2 --vram 6.8 --patience 4 --out $T --resume; try python bench.py own $T/best own-teacher24; try python prune.py $T/best 12; mv $T/best/keep.json $T/keep.json; rm -rf $T/last; }
try python train.py --base $T/best --keep "$(cat $T/keep.json)" --teacher $T/best --steps ${S_STEPS:-14000} --eval ${S_EVAL:-1000} --lr 1e-4 --sec 80 --patience 5 --out $S --resume
try python bench.py own $S/best own-si12; CUDA_VISIBLE_DEVICES= try python export.py $S/best; try python bench.py own_int8 $S/best own-si12-int8-cpu; rm -rf $S/last; echo REALDONE
