from huggingface_hub import HfFileSystem, hf_hub_download, HfApi
import pyarrow.parquet as pq, re, unicodedata, json, sys
import urllib.request
fs=HfFileSystem()
n=lambda s:" ".join(re.sub(r"[^\w\s\u0d80-\u0dff]"," ",unicodedata.normalize("NFC",s or"").replace("\u200d","").replace("\u200c","").lower()).split())
def col(r,f,c):
    with fs.open(f"datasets/{r}/{f}") as h: return pq.ParquetFile(h,pre_buffer=True).read(columns=c).to_pandas()
def schema(r,f):
    with fs.open(f"datasets/{r}/{f}") as h: p=pq.ParquetFile(h); print(r,f,p.metadata.num_rows,p.num_row_groups,p.schema_arrow.names)
yt=pq.read_table(hf_hub_download("SPEAK-ASR/youtube-sinhala-asr","data/test-00000-of-00001.parquet",repo_type="dataset"),columns=["text","video_id","uploader"]).to_pandas()
cs=pq.read_table(hf_hub_download("anonymous-asr-review/sinhala-code-switched-asr","data/test-00000-of-00001.parquet",repo_type="dataset"),columns=["transcription","speaker_id"]).to_pandas()
rd=[pq.read_table(hf_hub_download("heymeowcat/SinhalaASR-Bench",f"data/read-0000{i}-of-00002.parquet",repo_type="dataset"),columns=["text","speaker"]).to_pandas() for i in (0,1)]
import pandas as pd; rd=pd.concat(rd); print("read speakers",rd.speaker.nunique())
Y=set(map(n,yt.text)); R=set(map(n,rd.text)); C=set(map(n,cs.transcription))
def rep(name,T): T=set(map(n,T)); print(f"{name}: n={len(T)} ytTest {len(Y&T)}/{len(Y)} readTest {len(R&T)}/{len(R)} csTest {len(C&T)}/{len(C)}",flush=True)
for r in ["SinhaSpeech/sinhala-asr-data-v8","SPEAK-ASR/openslr-sinhala-asr"]:
    fl=[f for f in HfApi().list_repo_files(r,repo_type="dataset") if f.endswith("parquet")]; print(r,len(fl),fl[:4]); schema(r,fl[0])
d=col("SinhaSpeech/sinhala-asr-data-v8","train.parquet",None and [] or [x for x in ["transcript","text","sentence","source","speaker_id"] ])
print(d.columns,d.head(3).to_dict("records")); 
if "source" in d: print(d.source.value_counts().to_dict())
c=[x for x in ["transcript","text","sentence"] if x in d][0]; rep("SinhaSpeech v8 train",d[c])
for i in (0,1):
    t=col("SPEAK-ASR/youtube-sinhala-asr",f"data/train-0000{i}-of-00002.parquet",["text","video_id"]); rep(f"SPEAK yt train{i}",t.text); print("shared videos",len(set(t.video_id.dropna())&set(yt.video_id.dropna())),"of",yt.video_id.nunique())
t=pq.read_table(hf_hub_download("anonymous-asr-review/sinhala-code-switched-asr","data/train-00000-of-00001.parquet",repo_type="dataset"),columns=["transcription","speaker_id"]).to_pandas(); rep("cs train",t.transcription); print("cs spk",t.speaker_id.value_counts().to_dict(), cs.speaker_id.value_counts().to_dict())
