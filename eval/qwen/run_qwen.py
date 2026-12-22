"""run_qwen.py MANIFEST OUT.json NAME: Nerdstorm/Qwen3-ASR-0.6B-Sinhala-8bit (MLX, as released) on this Mac, as its card runs it: greedy, no language given,
max_tokens = 64 + 30 per second (the card's loop guard). Hyps are saved in manifest order; audio paths are remapped from the server to local copies."""
import sys, json, time, os, re, numpy as np, librosa, platform, subprocess
from mlx_audio.stt.utils import load_model
man, out, name = sys.argv[1:4]
SVAB = {os.path.basename(json.loads(l)["audio_path"]): "raw/svab/" + json.loads(l)["audio_path"] for l in open("raw/svab/data/manifests/audio_manifest.jsonl")}
REMAP = {"/workspace/stt/pub/": "pub/", "/workspace/stt/ytnoisy/": "ytnoisy/clips/", "/workspace/stt/indep/bank/": "raw/bank/sinhala-bank-audio/"}
def local(p):
    if p.startswith("/workspace/stt/indep/svab/"): return SVAB[os.path.basename(p)]
    for a, b in REMAP.items():
        if p.startswith(a): return b + p[len(a):]
    return p
def load(p):
    try: return librosa.load(p, sr=16000)[0]
    except Exception:   # some code-switched clips are AAC in an .mp3 name; libsndfile cannot read them, so decode with ffmpeg as the server did
        return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout, "f4")
def chunks(a, m=28 * 16000):
    "same as bench.py on the GPU: split >28 s audio at the quietest 0.2 s point (CHUNK=1 only; the card's own pipeline takes whole clips)"
    r = []
    while len(a) > m:
        s = a[m // 2:m]; e = np.convolve(s ** 2, np.ones(3200), "valid")[::160]; c = m // 2 + int(e.argmin()) * 160 + 1600; r.append(a[:c]); a = a[c:]
    return r + [a]
CHUNK = os.environ.get("CHUNK") == "1"
rows = [json.loads(l) for l in open(man)]
m = load_model("Nerdstorm/Qwen3-ASR-0.6B-Sinhala-8bit")
res = json.load(open(out)) if os.path.exists(out) else {}
part = out + ".part.json"   # resume after a crash: hyps and times so far
H, T = json.load(open(part)) if os.path.exists(part) else ([], [])
m.generate(np.zeros(16000, "f4"), max_tokens=8)
for i, r in enumerate(rows):
    if i < len(H): continue
    a = load(local(r["path"])); t = time.perf_counter()
    txt = " ".join(m.generate(c, max_tokens=int(64 + 30 * len(c) / 16000), temperature=0.0).text for c in (chunks(a) if CHUNK else [a]))
    T.append(time.perf_counter() - t); H.append(re.sub(r"\s+", " ", txt).strip())
    if i % 200 == 0: print(i, len(rows), round(T[-1], 2), H[-1][:60], flush=True); json.dump([H, T], open(part, "w"), ensure_ascii=False)
res[name] = dict(model="Nerdstorm/Qwen3-ASR-0.6B-Sinhala-8bit", hardware=f"{platform.machine()} {subprocess.run(['sysctl','-n','machdep.cpu.brand_string'],capture_output=True,text=True).stdout.strip()}",
                 rtf=round(sum(T) / sum(len(load(local(r['path']))) / 16000 for r in rows), 4), hyps=H, t=[round(x, 3) for x in T])
json.dump(res, open(out, "w"), ensure_ascii=False)
if os.path.exists(part): os.remove(part)
print("done", name, res[name]["rtf"])
