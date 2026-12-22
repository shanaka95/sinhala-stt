"""speed_cpu.py OUT.json: CPU timing of the released pipeline (transcribe.py: int8 ONNX, ONNX Runtime CPU) on the 82 SiWild clips.
Per system and repeat: wall time of transcribe() per clip (audio already decoded, so file reading is excluded), 1 warm-up clip first.
Systems: 24-layer int8 greedy, 24-layer int8 + word model, 12-layer int8 greedy, 12-layer int8 + word model. Run on an otherwise idle machine."""
import sys, os, json, time, platform, subprocess
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import transcribe as T
import librosa, numpy as np, onnxruntime as ort
rows = [json.loads(l) for l in open("ytnoisy/manifest.jsonl", encoding="utf8")]
audio = [librosa.load("ytnoisy/clips/" + os.path.basename(r["path"]), sr=16000)[0] for r in rows]
secs = sum(len(a) for a in audio) / 16000
T.librosa.load = lambda p, sr=16000: (p, sr)          # transcribe() gets the decoded array; same code path otherwise
words, s24, s12 = T.WORDS, T.OURS, T.load(T.HERE)
out = dict(machine=dict(platform=platform.platform(), cpu=subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"], capture_output=True, text=True).stdout.strip(),
                        cores=os.cpu_count(), onnxruntime=ort.__version__, threads="onnxruntime default (all cores)"), audio_s=secs, runs={})
REPS = int(os.environ.get("REPS", 5))
for name, (m, w) in {"24-layer int8": (s24, None), "24-layer int8 + word model": (s24, words), "12-layer int8": (s12, None), "12-layer int8 + word model": (s12, words)}.items():
    T.WORDS = w; T.transcribe(audio[0], m); tot = []
    for rep in range(REPS):
        t = time.perf_counter()
        for a in audio: T.transcribe(a, m)
        tot.append(time.perf_counter() - t)
    out["runs"][name] = dict(total_s=tot, rtf_mean=float(np.mean(tot) / secs), rtf_sd=float(np.std(tot, ddof=1) / secs), size_MB=round(os.path.getsize(os.path.join(T.LATEST if m is s24 else T.HERE, "model.int8.onnx")) / 2**20, 1))
    print(name, f"RTF {out['runs'][name]['rtf_mean']:.4f} ± {out['runs'][name]['rtf_sd']:.4f}", flush=True)
assert out["runs"] and all(len(v["total_s"]) == REPS for v in out["runs"].values())
json.dump(out, open(sys.argv[1], "w"), indent=1)
