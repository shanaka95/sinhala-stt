"""Overlap of public Sinhala test splits with the training splits that we (and baselines) used: shared videos, speakers, exact sentences."""
import json, re, unicodedata, pyarrow.parquet as pq
from huggingface_hub import HfFileSystem, HfApi
fs = HfFileSystem(); api = HfApi()
n = lambda s: " ".join(re.sub(r"[^\w\s\u0d80-\u0dff]", " ", unicodedata.normalize("NFC", s or "").replace("\u200d", "").lower()).split())
def cols(repo, f, c):
    with fs.open(f"datasets/{repo}/{f}") as h: return pq.ParquetFile(h).read(columns=c).to_pydict()
def files(repo, split): return [f for f in api.list_repo_files(repo, repo_type="dataset") if f.endswith(".parquet") and f"/{split}" in f]
def load(repo, split, c):
    out = {k: [] for k in c}
    for f in files(repo, split):
        d = cols(repo, f, c); [out[k].extend(d[k]) for k in c]
    return out
R = {}
yt = "SPEAK-ASR/youtube-sinhala-asr"; te = load(yt, "test", ["video_id", "text"]); tr = load(yt, "train", ["video_id", "text"])
sv = set(te["video_id"]) & set(tr["video_id"]); trs = set(map(n, tr["text"]))
R["yt_test_vs_train"] = dict(test_rows=len(te["text"]), test_videos=len(set(te["video_id"])), videos_also_in_train=len(sv),
                            test_rows_from_shared_videos=sum(v in sv for v in te["video_id"]), exact_sentence_in_train=sum(n(t) in trs for t in te["text"]))
cs = "anonymous-asr-review/sinhala-code-switched-asr"; te = load(cs, "test", ["speaker_id", "transcription"]); tr = load(cs, "train", ["speaker_id", "transcription"])
trs = set(map(n, tr["transcription"]))
R["cs_test_vs_train"] = dict(test_rows=len(te["transcription"]), test_speakers=sorted(set(te["speaker_id"])), train_speakers=sorted(set(tr["speaker_id"])),
                            exact_sentence_in_train=sum(n(t) in trs for t in te["transcription"]))
sb = "heymeowcat/SinhalaASR-Bench"; b = load(sb, "read", ["speaker", "text", "id"])
slr = "SPEAK-ASR/openslr-sinhala-asr"; s = load(slr, "train", ["speaker_id", "text", "file_id"])
bspk = {x.split("_")[-1] for x in b["speaker"]}; sspk = {str(x).split("_")[-1] for x in s["speaker_id"]}
btxt = set(map(n, b["text"])); stxt = set(map(n, s["text"])); bid = {x.split("/")[-1].split(".")[0] for x in b["id"]}; sid = {str(x).split("/")[-1].split(".")[0] for x in s["file_id"]}
R["sabench_vs_speakasr_openslr_train"] = dict(bench_rows=len(b["text"]), bench_speakers=len(bspk), speakers_also_in_train=len(bspk & sspk),
    bench_sentences=len(btxt), sentences_also_in_train=len(btxt & stxt), bench_ids=len(bid), file_ids_also_in_train=len(bid & sid),
    example_ids=dict(bench=sorted(b["id"])[:2], train=sorted(map(str, s["file_id"]))[:2]))
print(json.dumps(R, indent=1, ensure_ascii=False)); json.dump(R, open("contam_public.json", "w"), indent=1, ensure_ascii=False)
