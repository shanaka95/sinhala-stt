"""make_curve.py: bank + code-switched clips mixed with held-out MUSAN noise (test split only: noise/split.json, never used in training)
at 20/10/5/0 dB SNR, 3 kinds x 3 independent draws -> curve/*.wav + curve/manifest.jsonl (set = "<kind><snr>_s<draw>_<bank|svab>")."""
import json, os, numpy as np, soundfile as sf, librosa
os.chdir("/workspace/stt"); SR = 16000; T = json.load(open("noise/split.json"))["test"]
def load(f, n, rng):
    a, sr = sf.read(f, dtype="float32", always_2d=True); a = a[:, 0]
    if sr != SR: a = librosa.resample(a, orig_sr=sr, target_sr=SR)
    if len(a) < n: a = np.tile(a, n // len(a) + 1)
    s = rng.integers(0, len(a) - n + 1); return a[s:s + n]
pw = lambda x: float(np.mean(x ** 2)) + 1e-10
def mix(x, z, snr): y = x + z * np.sqrt(pw(x) / (pw(z) * 10 ** (snr / 10))); return (y / max(1, np.abs(y).max() / .99)).astype("f4")
_x, _z = .1 * np.sin(np.arange(SR) / 7.), .1 * np.random.default_rng(0).standard_normal(SR)
assert abs(10 * np.log10(pw(_x) / pw(mix(_x, _z, 10) - _x)) - 10) < .01   # SNR is what we ask for (no clipping at this level)
rows = [json.loads(l) for l in open("indep/manifest.jsonl")]; out = []; os.makedirs("curve", exist_ok=True)
for draw in range(3):
    for kind in ("noise", "music", "babble"):
        for snr in (20, 10, 5, 0):
            rng = np.random.default_rng([draw, ["noise", "music", "babble"].index(kind), snr])
            for i, r in enumerate(rows):
                x, _ = librosa.load(r["path"], sr=SR); n = len(x)
                z = sum(load(T["speech"][rng.integers(len(T["speech"]))], n, rng) for _ in range(rng.integers(3, 7))) if kind == "babble" else load(T[kind][rng.integers(len(T[kind]))], n, rng)
                p = f"curve/{kind}{snr}_s{draw}_{i:03d}.wav"; sf.write(p, mix(x, z, snr), SR)
                out.append(dict(r, path="/workspace/stt/" + p, set=f"{kind}{snr}_s{draw}_{r['set']}"))
open("curve/manifest.jsonl", "w").write("".join(json.dumps(o, ensure_ascii=False) + "\n" for o in out)); print(len(out), "clips")
