"""Checks whether SiWild source videos (or their sentences) appear in public Sinhala ASR training sets that baselines trained on."""
import json, glob, os, re, unicodedata, pyarrow.parquet as pq
from huggingface_hub import HfFileSystem, HfApi
fs = HfFileSystem()
vids = sorted({os.path.basename(p)[:-10] for p in glob.glob("../raw/yt/*.info.json")})
man = [json.loads(l) for l in open("../ytnoisy/manifest.jsonl")]
n = lambda s: " ".join(re.sub(r"[^\w\s\u0d80-\u0dff]", " ", unicodedata.normalize("NFC", s or "").replace("\u200d", "").lower()).split())
refs = [n(r["text"]) for r in man]
def cols(repo, f, c):
    with fs.open(f"datasets/{repo}/{f}") as h: return pq.ParquetFile(h).read(columns=c).to_pydict()
out = {}
files = [f for f in HfApi().list_repo_files("SPEAK-ASR/youtube-sinhala-asr", repo_type="dataset") if f.endswith(".parquet")]
for f in files:
    d = cols("SPEAK-ASR/youtube-sinhala-asr", f, ["video_id", "text", "uploader"])
    shared = sorted(set(d["video_id"]) & set(vids))
    texts = set(map(n, d["text"]))
    out[f] = dict(rows=len(d["video_id"]), videos=len(set(d["video_id"])), shared_videos=shared,
                  exact_sentence_hits=sum(r in texts for r in refs),
                  uploaders=sorted(set(d["uploader"]))[:0])
    print(f, out[f], flush=True)
json.dump(dict(siwild_videos=vids, checks=out), open("contam_siwild.json", "w"), indent=1)
