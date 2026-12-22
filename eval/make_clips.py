"""make_clips.py: cut test clips from raw/yt/*.wav -> ytnoisy/clips/*.wav + ytnoisy/candidates.jsonl.
Windows of 6-14 s spread evenly over each video (not the first/last 30 s), cut at the quietest nearby moment; a window is kept only if most of it is louder
than the video's noise floor (speech-like). SNR estimate = loud-frame level minus quiet-frame level (rough; reported, not used for selection)."""
import json, os, glob, numpy as np, soundfile as sf
SR, PER, rng = 16000, 17, np.random.default_rng(0)
os.makedirs("ytnoisy/clips", exist_ok=True); out = []
def frames_db(a, hop=480): # 30 ms frames
    n = len(a) // hop; f = a[:n * hop].reshape(n, hop); return 10 * np.log10((f ** 2).mean(1) + 1e-10)
for path in sorted(glob.glob("raw/yt/*.wav")):
    vid = os.path.basename(path)[:-4]; info = json.load(open(f"raw/yt/{vid}.info.json"))
    a, _ = sf.read(path, dtype="float32"); db = frames_db(a); floor = np.percentile(db, 10)
    T = len(a) / SR; starts = np.linspace(30, T - 45, PER * 3); kept = 0
    for s in rng.permutation(starts):
        if kept == PER: break
        L = rng.uniform(6, 14); i, j = int(s * SR / 480), int((s + L) * SR / 480)
        win = lambda c: c - 50 + int(np.argmin(db[c - 50:c + 50]))         # quietest frame within +-1.5 s
        i, j = win(i), win(j)
        seg = db[i:j]
        if not (5 <= (j - i) * 0.03 <= 15.5) or (seg > floor + 10).mean() < 0.6: continue
        if any(abs(o["start"] - i * 0.03) < 20 for o in out if o["video"] == vid): continue   # keep clips >= 20 s apart
        snr = float(np.percentile(seg, 90) - np.percentile(seg, 10))
        cid = f"{vid}_{int(i * 0.03):05d}"; sf.write(f"ytnoisy/clips/{cid}.wav", a[i * 480:j * 480], SR)
        out.append(dict(id=cid, video=vid, start=round(i * 0.03, 2), end=round(j * 0.03, 2), dur=round((j - i) * 0.03, 2), snr_db=round(snr, 1),
                        channel=info["channel"], license=info.get("license") or "standard YouTube licence", title=info["title"]))
        kept += 1
    print(vid, kept, info.get("license"))
out.sort(key=lambda o: (o["video"], o["start"]))
open("ytnoisy/candidates.jsonl", "w", encoding="utf8").write("".join(json.dumps(o, ensure_ascii=False) + "\n" for o in out))
print(len(out), "clips,", round(sum(o["dur"] for o in out) / 60, 1), "min; SNR median", np.median([o["snr_db"] for o in out]))
