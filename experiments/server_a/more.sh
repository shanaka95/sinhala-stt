# keep improving the small model: same teacher, fresh learning rate. Re-running resumes.
cd /workspace/stt; . .venv/bin/activate; export HF_HOME=/workspace/stt/hf HF_HUB_OFFLINE=1 TRANSFORMERS_VERBOSITY=error USE_HUB_KERNELS=NO HF_HUB_DISABLE_PROGRESS_BARS=1
S=runs/si12b; for i in 1 2 3; do python train.py --base runs/si12/best --layers 12 --teacher runs/teacher24/best --steps 24000 --eval 1000 --lr 8e-5 --sec 80 --patience 8 --out $S --resume && break; sleep 30; done
python bench.py own $S/best own-si12b; CUDA_VISIBLE_DEVICES= python export.py $S/best; python bench.py own_int8 $S/best own-si12b-int8-cpu; rm -rf $S/last; echo MOREDONE
