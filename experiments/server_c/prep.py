# Packs all training audio as 16 kHz FLAC into data/pack.bin + data/index.jsonl; holds out test speakers/sentences.
import io,json,os,glob,re,subprocess,tempfile,sys,random,numpy as np,soundfile as sf,pyarrow.parquet as pq
from multiprocessing import Pool
from rapidfuzz import process,fuzz
from huggingface_hub import hf_hub_download
from norm import norm
def dec(b):
    try: a,sr=sf.read(io.BytesIO(b),dtype="float32",always_2d=True); a=a.mean(1)
    except Exception: a=None
    if a is None or sr!=16000:
        with tempfile.NamedTemporaryFile() as t:
            t.write(b);t.flush(); a=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",t.name,"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True,timeout=60,check=True).stdout,"f4")
    return a
def enc(a):
    o=io.BytesIO(); sf.write(o,a,16000,format="FLAC",subtype="PCM_16"); return o.getvalue()
def work(x):
    b,t,src=x
    try: a=dec(b); return enc(a),norm(t),len(a)/16000,src
    except Exception as e: return None
D=lambda r,f:hf_hub_download(r,f,repo_type="dataset")
cols=lambda p,c:pq.read_table(p,columns=c).to_pydict()
bench=[cols(D("heymeowcat/SinhalaASR-Bench",f"data/read-0000{i}-of-00002.parquet"),["text","speaker"]) for i in(0,1)]
test_spk={s.split("_")[1] for b in bench for s in b["speaker"]}
yt=cols(D("SPEAK-ASR/youtube-sinhala-asr","data/test-00000-of-00001.parquet"),["text"])["text"]
exact={norm(t) for b in bench for t in b["text"]}
man=[json.loads(l) for l in open("testset/manifest.jsonl")]
fz=list({norm(t) for t in yt}|{norm(r["text"]) for r in man if r["set"]!="omni"})
def keep(ts):
    n=[norm(t) for t in ts]; s=process.cdist(n,fz,scorer=fuzz.ratio,workers=12,dtype=np.uint8,score_cutoff=88).max(1)
    return [x not in exact and y<88 and len(x)>1 for x,y in zip(n,s)]
if __name__=="__main__":
    out=open("data/pack.bin","wb"); idx=open("data/index.jsonl","w"); off=0; st={}
    def put(r,split):
        global off
        if r is None: st["bad"]=st.get("bad",0)+1; return
        b,t,d,src=r; cps=len(t)/max(d,.1)
        if not .6<=d<=24 or not t or cps>24 or cps<1.5: st["filt_"+src]=st.get("filt_"+src,0)+1; return
        out.write(b); idx.write(json.dumps(dict(o=off,n=len(b),t=t,d=round(d,2),s=src,split=split),ensure_ascii=False)+"\n"); off+=len(b)
        k=(src,split); st[k]=st.get(k,0)+d/3600
    with Pool(11) as P:
        for r in json.load(open("data/omni_segs.json")) : put(work((open(r["p"],"rb").read(),r["t"],"omni")),"train")
        # a little English so Latin-script spelling is not forgotten
        T={l.split(" ",1)[0]:l.split(" ",1)[1] for f in glob.glob("data/LibriSpeech/*/*/*/*.trans.txt") for l in open(f)}
        F=[f for f in sorted(glob.glob("data/LibriSpeech/*/*/*/*.flac"))]
        for r in P.imap(work,((open(f,"rb").read(),T[os.path.basename(f)[:-5]],"en") for f in F),chunksize=16): put(r,"train")
        val=[("yt","SPEAK-ASR/youtube-sinhala-asr","text"),("cs","anonymous-asr-review/sinhala-code-switched-asr","transcription")]
        jobs=[(D(r,"data/validation-00000-of-00001.parquet"),s,c,"val") for s,r,c in val]
        jobs+=[(p,os.path.basename(p)[:-9] ,"transcription" if "/cs" in p else "text","train") for p in sorted(glob.glob("data/casual/*.parquet")) if "omni" not in p]
        jobs+=[(p,"slr","text","train") for p in sorted(glob.glob("data/slr52/*.parquet"))]
        for p,s,c,split in jobs:
            t=pq.read_table(p); T=t[c].to_pylist(); k=keep(T); sp=t["speaker_id"].to_pylist() if s=="slr" else None
            if sp:
                sp=[str(x).split("_")[-1] for x in sp]; k=[a and b not in test_spk for a,b in zip(k,sp)]
            st["drop_"+s]=st.get("drop_"+s,0)+k.count(False)
            A=t["audio"].combine_chunks().field("bytes") if hasattr(t["audio"],"combine_chunks") else None
            sv=lambda i:"val" if split=="val" or(sp and sp[i]in VAL) else "train"
            VAL={"016b4"} if not sp else set(json.load(open("data/valspk.json")))
            I=[i for i in range(len(T)) if k[i]]
            for i,r in zip(I,P.imap((work),((A[i].as_py(),T[i],s) for i in I),chunksize=32)): put(r,sv(i))
            print(p,{str(a):round(b,2) for a,b in st.items()},flush=True)
            if "slr52" in p: os.remove(p)
