# Cuts the 60 s omnilingual training clips into <=14 s pieces at sentence ends, using CTC forced alignment.
import json,glob,re,os,torch,torchaudio,soundfile as sf,pyarrow.parquet as pq
from transformers import AutoProcessor,AutoModelForCTC
from prep import dec
from norm import norm
i="hf-audio/omniasr-ctc-300m-v2"; pr=AutoProcessor.from_pretrained(i); m=AutoModelForCTC.from_pretrained(i,dtype=torch.float16).cuda().eval(); V=pr.tokenizer.get_vocab()
os.makedirs("data/omni_seg",exist_ok=True); out=[]; sc=[]
for p in sorted(glob.glob("data/casual/omni*.parquet")):
    for r in pq.read_table(p).to_pylist():
        S=[norm(re.sub(r"<[^>]+>"," ",s)) for s in r["raw_text"].split("\n")]; S=[s for s in S if s]; a=dec(r["audio"]["bytes"])
        ids=[];own=[]
        for k,s in enumerate(S):
            t=[V[c] for c in s+" " if c in V]; ids+=t; own+=[k]*len(t)
        with torch.inference_mode(): lp=m(**pr(a,sampling_rate=16000,return_tensors="pt").to("cuda",torch.float16)).logits.float().log_softmax(-1)
        try: al,s=torchaudio.functional.forced_align(lp.cpu(),torch.tensor([ids]),blank=0)
        except Exception as e: print("skip",e); continue
        sp=torchaudio.functional.merge_tokens(al[0],s[0].exp()); f=len(a)/lp.shape[1]
        b={}
        for x,k in zip(sp,own): q=b.setdefault(k,[x.start,x.end,[]]); q[1]=x.end; q[2].append(x.score)
        ks=sorted(b); cur=None
        def flush():
            if cur and cur[2]>.25: 
                s0=max(0,int(cur[0]*f)-2400); e0=min(len(a),int(cur[1]*f)+2400); n=f"data/omni_seg/{len(out):05d}.flac"; sf.write(n,a[s0:e0],16000); out.append(dict(p=n,t=" ".join(S[k] for k in cur[3]))); sc.append((e0-s0)/16000)
        for k in ks:
            s0,e0,q=b[k]; q=sum(q)/len(q)
            if cur and (e0-cur[0])*f/16000<=14: cur=[cur[0],e0,min(cur[2],q),cur[3]+[k]]
            else: flush(); cur=[s0,e0,q,[k]]
        flush()
json.dump(out,open("data/omni_segs.json","w"),ensure_ascii=False); print(len(out),"segments",sum(sc)/3600,"h")
