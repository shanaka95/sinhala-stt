#!/bin/bash
# run_seeds.sh: t2 recipe retrained from teacher24 (exact original command) with seeds 1, 2 and a no-real-noise ablation (seed 0), then scored like the others.
cd /workspace/stt/seeds; export HF_HOME=/workspace/.hf_home USE_HUB_KERNELS=NO HF_HUB_OFFLINE=1 TRANSFORMERS_VERBOSITY=error; PY=/workspace/tts/env/bin/python
until [ "$(stat -c %s data/pack.bin 2>/dev/null)" = 6310144326 ] && [ -z "$(ls -A data | grep '^\.')" ]; do sleep 60; done; echo data ready
$PY - <<'P' || exit 1
import random, numpy as np, train
a = np.random.default_rng(0).standard_normal(16000).astype("f4")
assert train.bank(), "noise bank missing"; changed = any(not np.array_equal(train.real(a.copy(), random.Random(s)), a) for s in range(20))
train.NB = {}; same = all(np.array_equal(train.real(a.copy(), random.Random(s)), a) for s in range(20))
assert changed and same; print("self-check ok: real() mixes noise normally and is a no-op with --no_real")
P
T="--base ../runs/teacher24full --layers 24 --steps 20000 --eval 1000 --lr 5e-5 --sec 90 --accum 2 --vram 10.5 --casual .6 --patience 6"
for r in "nonoise --seed 0 --no_real" "seed1 --seed 1" "seed2 --seed 2"; do
  set -- $r; n=$1; shift
  [ -f runs/$n/best/model.safetensors ] && grep -q TRAINDONE $n.log 2>/dev/null || $PY train.py $T --out runs/$n "$@" > $n.log 2>&1
  tail -1 $n.log; rm -rf runs/$n/last
done
cd /workspace/stt; while pgrep -f "[r]un_exp.sh" >/dev/null; do sleep 60; done
for n in nonoise seed1 seed2; do
  MANIFEST=both.jsonl RESULTS=results_seeds.json $PY bench.py own seeds/runs/$n/best own-$n 2>&1 | grep -E "^##|^   |Error"
  MANIFEST=curve/manifest.jsonl RESULTS=results_curve.json $PY bench.py own seeds/runs/$n/best own-$n 2>&1 | grep -E "^##|Error"
  OWN=seeds/runs/$n/best OWN_NAME=own-$n+LM MODELS=own-$n+LM $PY bench_lm.py both.jsonl results_lm_seeds.json 2>&1 | grep -E "LM|Error"
done
echo SEEDS_DONE
