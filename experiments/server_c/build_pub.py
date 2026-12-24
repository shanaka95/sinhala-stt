# build_pub.py: full public Sinhala test splits -> /workspace/stt/pub/{audio,manifest.jsonl}. Audio bytes are written as-is (no re-encoding).
import json, os, re, pyarrow.parquet as pq
from huggingface_hub import hf_hub_download
O = "/workspace/stt/pub"; os.makedirs(O + "/audio", exist_ok=True)
ext = lambda b: ".flac" if b[:4] == b"fLaC" else ".wav" if b[:4] == b"RIFF" else ".ogg" if b[:4] == b"OggS" else ".mp3"
rows = []
def add(set_, repo, files, txt, meta):
    for f in files:
        p = hf_hub_download(repo, f, repo_type="dataset"); t = pq.read_table(p).to_pylist()
        for i, r in enumerate(t):
            b = r["audio"]["bytes"]; k = f"{set_}_{len([x for x in rows if x['set'].startswith(set_)]):05d}"
            path = f"{O}/audio/{k}{ext(b)}"; open(path, "wb").write(b)
            text = txt(r); rows.append(dict(set=meta(r) if callable(meta) else set_, path=path, text=text, dur=r.get("duration") or 0,
                        mixed=bool(re.search("[A-Za-z]{2}", text)), src={c: r[c] for c in r if c not in ("audio",) and isinstance(r[c], (str, int, float, bool))}))
        os.remove(os.path.realpath(p)); print(f, len(rows), flush=True)
add("sabench", "heymeowcat/SinhalaASR-Bench", [f"data/read-0000{i}-of-00002.parquet" for i in (0, 1)], lambda r: r["text"], "sabench")
add("yt", "SPEAK-ASR/youtube-sinhala-asr", ["data/test-00000-of-00001.parquet"], lambda r: r["text"], lambda r: "yt_noisy" if r["has_noise"] else "yt_clean")
add("cs", "anonymous-asr-review/sinhala-code-switched-asr", ["data/test-00000-of-00001.parquet"], lambda r: r["transcription"], "codesw")
add("omni", "facebook/omnilingual-asr-corpus", ["data/sin_Sinh/test-00000-of-00001.parquet"], lambda r: re.sub(r"<[^>]+>", " ", r["raw_text"]), "omni")
import soundfile as sf, librosa
for r in rows:
    if not r["dur"]: r["dur"] = librosa.get_duration(path=r["path"])
with open(O + "/manifest.jsonl", "w") as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False, default=str) + "\n")
from collections import Counter
c = Counter(r["set"] for r in rows); print({k: (v, round(sum(r["dur"] for r in rows if r["set"] == k) / 3600, 2)) for k, v in c.items()})
