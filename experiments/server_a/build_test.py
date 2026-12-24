# Builds /workspace/stt/testset (16 kHz wav + manifest.jsonl); deterministic.
import json,os,re,random,subprocess,soundfile as sf,numpy as np,pyarrow.parquet as pq
from huggingface_hub import hf_hub_download
from norm import norm
from rapidfuzz import process,fuzz
D=lambda r,f:pq.read_table(hf_hub_download(r,f,repo_type="dataset")).to_pylist()
# SinhaSpeech train transcripts (v6, as used for run12): leaked test clips are dropped by fuzzy match
seen=[t for t in json.load(open("sinha_v6_train.json"))]
def clean(rows):
    b=process.cdist([norm(r["text"]) for r in rows],seen,scorer=fuzz.ratio,workers=12,dtype=np.uint8,score_cutoff=75).max(1); k=[r for r,x in zip(rows,b) if x<75]; print("clean",len(k),"of",len(rows)); return k
out=[];os.makedirs("testset",exist_ok=True)
def add(s,rows,txt,**kw):
    for i,r in enumerate(rows):
        open("x.bin","wb").write(r["audio"]["bytes"]); a=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i","x.bin","-f","f32le","-ac","1","-ar","16000","-"],capture_output=True,check=True,timeout=30).stdout,"f4")
        p=f"/workspace/stt/testset/{s}_{i:03d}.wav"; sf.write(p,a,16000)
        t=txt(r); out.append(dict(set=s,path=p,text=t,dur=len(a)/16000,mixed=bool(re.search("[A-Za-z]{2}",t)),src={k:v for k,v in r.items() if isinstance(v,(str,int,float)) and k not in("text","raw_text","prompt")}))
pick=lambda L,n:random.Random(0).sample(L,n)
rd=sum((D("heymeowcat/SinhalaASR-Bench",f"data/read-0000{i}-of-00002.parquet") for i in(0,1)),[])
add("read",pick(clean(random.Random(1).sample([r for r in rd if len(r["text"].split())>=4],1500)),80),lambda r:r["text"])
yt=clean(D("SPEAK-ASR/youtube-sinhala-asr","data/test-00000-of-00001.parquet"))
add("youtube",sum((pick(L,min(45,len(L))) for L in([r for r in yt if r["is_code_mixed"]],[r for r in yt if not r["is_code_mixed"]])),[]),lambda r:r["text"])
add("codesw",D("anonymous-asr-review/sinhala-code-switched-asr","data/test-00000-of-00001.parquet"),lambda r:r["transcription"])
add("omni",pick(D("facebook/omnilingual-asr-corpus","data/sin_Sinh/test-00000-of-00001.parquet"),20),lambda r:re.sub(r"<[^>]+>"," ",r["raw_text"]))
with open("testset/manifest.jsonl","w") as f:
    for o in out:f.write(json.dumps(o,ensure_ascii=False,default=str)+"\n")
for s in("read","youtube","codesw","omni"):
    x=[o for o in out if o["set"]==s];print(s,len(x),round(sum(o["dur"] for o in x)/60,1),"min mixed",sum(o["mixed"] for o in x))
