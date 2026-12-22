"""SinhalaASR-Bench utterance ids (prefix 'slr52_' removed) found in each split of SPEAK-ASR/openslr-sinhala-asr (the OpenSLR-52 split most baselines train on)."""
import json, pyarrow.parquet as pq
from huggingface_hub import HfFileSystem, HfApi
fs = HfFileSystem(); api = HfApi()
def col(repo, f, c):
    with fs.open(f"datasets/{repo}/{f}") as h: return pq.ParquetFile(h).read(columns=c).to_pydict()
b = set()
for f in [x for x in api.list_repo_files("heymeowcat/SinhalaASR-Bench", repo_type="dataset") if x.endswith(".parquet")]:
    b |= {i.split("_", 1)[1] for i in col("heymeowcat/SinhalaASR-Bench", f, ["id"])["id"]}
R = {"bench_ids": len(b)}
for split in ("train", "validation", "test"):
    ids = set()
    for f in [x for x in api.list_repo_files("SPEAK-ASR/openslr-sinhala-asr", repo_type="dataset") if x.endswith(".parquet") and f"/{split}-" in x]:
        ids |= set(map(str, col("SPEAK-ASR/openslr-sinhala-asr", f, ["file_id"])["file_id"]))
    R[split] = len(b & ids)
print(R); json.dump(R, open("contam_sabench_ids.json", "w"))
