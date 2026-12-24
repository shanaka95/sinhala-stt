"""lm_corpus.py: Sinhala text for the word language model -> data2/lm/corpus.txt (one normalised sentence per line).
Web text (FineWeb-2 sin_Sinh, ODC-By) + Wikipedia + our training transcripts x3. Any sentence sharing 5 words in a row with a test or validation transcript is dropped."""
import glob,json,re,sys,os,hashlib,pyarrow.parquet as pq
sys.path.insert(0,"/workspace/stt"); from norm import norm
from train import CHARS
OK=set(CHARS[2:]); D="/workspace/stt/data2"; os.makedirs(D+"/lm",exist_ok=True)
grams=lambda w:{" ".join(w[i:i+5]) for i in range(len(w)-4)}
held=[json.loads(l)["text"] for l in open("/workspace/stt/testset/manifest.jsonl")]+[json.loads(l)["t"] for l in open(D+"/index_a.jsonl") if '"split": "val"' in l]
held+= [json.loads(l)["t"] for f in glob.glob(D+"/heldout_*.jsonl") for l in open(f)]
BAN=set().union(*(grams(norm(t).split()) for t in held)); print("held-out texts",len(held),"banned 5-word runs",len(BAN),flush=True)
seen=set(); out=open(D+"/lm/corpus.txt","w",encoding="utf8"); n=dict(web=0,wiki=0,ours=0,banned=0)
def put(t,k,rep=1):
    t=norm(t); w=t.split()
    if len(w)<3 or not set(t)<=OK or sum("\u0d80"<=c<="\u0dff" for c in t)<.6*len(t.replace(" ","")): return
    if grams(w)&BAN: n["banned"]+=1; return
    h=hashlib.md5(t.encode()).digest()[:8]
    if h in seen: return
    seen.add(h); out.write((t+"\n")*rep); n[k]+=1
split=lambda s:re.split(r"(?<=[.!?।])\s+|\n+",s)
for f in sorted(glob.glob(D+"/fw2/**/*.parquet",recursive=True))+sorted(glob.glob(D+"/wiki/**/*.parquet",recursive=True)):
    k="wiki" if "/wiki/" in f else "web"
    for b in pq.ParquetFile(f).iter_batches(batch_size=2000,columns=["text"]):
        for doc in b.column(0).to_pylist():
            for s in split(doc): put(s,k)
    print(f.split("/")[-1],n,flush=True)
for f in [D+"/index_a.jsonl"]+glob.glob(D+"/extra_text_*.jsonl"):
    for l in open(f):
        r=json.loads(l)
        if r.get("split","train")=="train": put(r["t"],"ours",3)
print("CORPUSDONE",n)
