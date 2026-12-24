from huggingface_hub import hf_hub_download, HfApi
import pandas as pd, pyarrow.parquet as pq
D=lambda r,f:hf_hub_download(r,f,repo_type="dataset")
pd.set_option("display.width",250,"display.max_colwidth",160)
for r,f in [("SPEAK-ASR/youtube-sinhala-asr","data/test-00000-of-00001.parquet"),("facebook/omnilingual-asr-corpus","data/sin_Sinh/test-00000-of-00001.parquet"),("disco-eth/WorldSpeech","data/si_lk/test-00001.parquet"),("anonymous-asr-review/sinhala-code-switched-asr","data/test-00000-of-00001.parquet"),("heymeowcat/SinhalaASR-Bench","data/read-00000-of-00002.parquet")]:
    p=D(r,f); t=pq.read_table(p); d=t.drop(["audio"]).to_pandas()
    print("=====",r,len(d),list(d.columns)); 
    for c in d.columns:
        if d[c].nunique()<30: print(c,d[c].value_counts().to_dict())
        elif d[c].dtype.kind=='f': print(c,d[c].describe().round(2).to_dict(),'sum h',d[c].sum()/3600)
    print(d.sample(6,random_state=1).to_dict("records"))
