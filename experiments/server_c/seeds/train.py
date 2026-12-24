# Fine-tunes a (layer-pruned) omniASR CTC encoder with a compact Sinhala+Latin character head.
import os; os.environ.setdefault('PYTORCH_CUDA_ALLOC_CONF','expandable_segments:True')
import argparse,io,json,math,os,random,time,re,numpy as np,soundfile as sf,torch,torch.nn as nn,torch.nn.functional as F
from jiwer import cer,wer
from norm import skel
p=argparse.ArgumentParser(); A=p.add_argument
A("--base",default="hf-audio/omniasr-ctc-300m-v2");A("--layers",type=int,default=12);A("--steps",type=int,default=100);A("--lr",type=float,default=5e-5)
A("--sec",type=float,default=90,help="padded audio seconds per micro-batch");A("--accum",type=int,default=1);A("--out",default="runs/smoke");A("--eval",type=int,default=1000);A("--casual",type=float,default=.4);A("--patience",type=int,default=8);A("--resume",action="store_true");A("--keep",default="",help="json list of layer indices to keep from --base");A("--teacher",default="",help="run dir of the larger model to distil from");A("--vram",type=float,default=6.3,help="GB cap: the GPU is shared with the TTS project");A("--seed",type=int,default=0,help="0 = the original run");A("--no_real",action="store_true",help="ablation: no real noise/echo/codec mixing (real() returns its input)")
SR=16000
CHARS=["<blank>","<pad>"," "]+[c for c in (chr(i) for i in range(0x0d82,0x0df4)) if __import__("unicodedata").category(c)[0] in"LM"]+list("abcdefghijklmnopqrstuvwxyz0123456789")
C2I={c:i for i,c in enumerate(CHARS)}
encode=lambda t:[C2I[c] for c in t if c in C2I]
def decode(ids):
    o=[];l=-1
    for i in ids:
        if i!=l and i>1:o.append(CHARS[i])
        l=i
    return "".join(o)
def load(b): return sf.read(io.BytesIO(b),dtype="float32")[0]
def znorm(a): return (a-a.mean())/np.sqrt(a.var()+1e-7)
NB=None
MUL=dict(parl=.6,en=.6,pod=2.,yt=1.5)   # share of the casual draw: podcasts and YouTube talk are the target, parliament is formal
def bank():
    "training-only noise pieces (noisebank.py), read lazily once per data worker; memory-mapped so ten workers share one copy"
    global NB
    if NB is None and os.path.exists("data/nb_noise.npy"):
        NB={k:(np.load(f"data/nb_{k}.npy",mmap_mode="r"),np.load(f"data/nb_{k}_off.npy")) for k in("noise","music","speech","point","rir")}
    return NB
def piece(k,r,n=None):
    x,o=bank()[k]; i=r.randrange(len(o)-1); p=np.asarray(x[o[i]:o[i+1]],"f4")/32767
    if n is None: return p
    if len(p)<n: p=np.tile(p,n//len(p)+1)
    s=r.randrange(len(p)-n+1); return p[s:s+n]
def real(a,r):
    "room echo, real background (noise, music, chatter, other sounds), cheap phone/webcam codecs, gain and clipping"
    if not bank(): return a
    pw=lambda x:float((x**2).mean())+1e-10; n=len(a)
    if r.random()<.25:
        h=piece("rir",r); h=h[int(np.argmax(np.abs(h))):][:SR]; y=np.convolve(a,h)[:n] if len(h)<64 else np.fft.irfft(np.fft.rfft(a,2*n)*np.fft.rfft(h,2*n))[:n]
        y=y*np.sqrt(pw(a)/pw(y)); w=r.uniform(.5,1); a=(w*y+(1-w)*a).astype("f4")
    if r.random()<.45:
        k=r.choices(["noise","music","speech","point"],[.3,.25,.3,.15])[0]
        z=sum(piece("speech",r,n) for _ in range(r.randint(3,6))) if k=="speech" else piece(k,r,n)
        snr=r.uniform(5,20) if k=="speech" else r.uniform(0,20); a=(a+z*np.sqrt(pw(a)/(pw(z)*10**(snr/10)))).astype("f4")
    if r.random()<.15:   # 8 kHz phone line, mu-law 8-bit
        b=np.interp(np.arange(0,n,2),np.arange(n),a); m=np.abs(b).max()+1e-6; q=np.sign(b/m)*np.log1p(255*np.abs(b/m))/np.log(256); q=np.round(q*127)/127
        b=np.sign(q)*(256**np.abs(q)-1)/255*m; a=np.interp(np.arange(n)/2,np.arange(len(b)),b).astype("f4")
    if r.random()<.15:   # loud mic / automatic gain: clipped peaks
        g=r.uniform(1.5,6)/(np.abs(a).max()+1e-6); a=np.clip(a*g,-1,1).astype("f4") if r.random()<.5 else (np.tanh(a*g)).astype("f4")
    return a
def augment(a,r):
    a=real(a,r)
    if r.random()<.5:  # speed 0.88-1.12
        f=r.uniform(.88,1.12); a=np.interp(np.arange(0,len(a)-1,f),np.arange(len(a)),a).astype("f4")
    if r.random()<.25: # phone band
        X=np.fft.rfft(a); f=np.fft.rfftfreq(len(a),1/SR); X[(f<r.uniform(0,300))|(f>r.uniform(3000,4000))]=0; a=np.fft.irfft(X,len(a)).astype("f4")
    if r.random()<.2:  # coloured noise, 8-30 dB SNR
        n=np.random.default_rng(r.getrandbits(32)).standard_normal(len(a)); X=np.fft.rfft(n); X/=np.maximum(np.arange(len(X)),20)**r.uniform(0,.8); n=np.fft.irfft(X,len(a)); a=a+(n*np.sqrt((a**2).mean()/(n**2).mean()+1e-12)*10**(-r.uniform(8,30)/20)).astype("f4")
    return a
def collate(X):
    L=[len(a) for a,_ in X]; x=np.zeros((len(X),max(L)),"f4"); m=np.zeros((len(X),max(L)),"i8")
    for i,(a,_) in enumerate(X): x[i,:L[i]]=a; m[i,:L[i]]=1
    return torch.from_numpy(x)[:,None],torch.from_numpy(m),[t for _,t in X]
class Stream(torch.utils.data.IterableDataset):
    def __init__(s,rows,sec,casual,seed): s.rows,s.sec,s.casual,s.seed=rows,sec,casual,seed
    def __iter__(s):
        w=torch.utils.data.get_worker_info(); r=random.Random(s.seed*1000+w.id); FH={}
        rd=lambda x:(FH.get(x.get("p","pack")) or FH.setdefault(x.get("p","pack"),open(f"data/{x.get('p','pack')}.bin","rb")))
        G={}
        for x in s.rows: G.setdefault(x["s"],[]).append(x)
        cas=[k for k in G if k!="slr"]; W=[sum(x["d"] for x in G[k])**.7*MUL.get(k,1) for k in cas]
        def one():
            k="slr" if not cas or r.random()>s.casual else r.choices(cas,W)[0]; x=r.choice(G[k]); h=rd(x); h.seek(x["o"]); return load(h.read(x["n"])),x["t"]
        while 1:
            P=[]
            for _ in range(160):
                a,t=one()
                if r.random()<.25 and len(a)<9*SR: b,u=one(); a=np.concatenate([a,np.zeros(r.randrange(800,6400),"f4"),b*np.float32(np.sqrt((a**2).mean()/((b**2).mean()+1e-9)+1e-9).clip(.3,3))]); t=t+" "+u
                if len(a)<=24*SR: P.append((znorm(augment(a,r)),t))
            P.sort(key=lambda x:len(x[0])); B=[];b=[]
            for x in P:
                if b and len(x[0])*(len(b)+1)>s.sec*SR: B.append(b); b=[]
                b.append(x)
            B.append(b); r.shuffle(B)
            for b in B: yield collate(b)
def build(base,layers,resume=None,keep=None):
    from transformers import AutoModelForCTC,AutoProcessor
    if resume or os.path.exists(base+"/chars.json"):
        m=AutoModelForCTC.from_pretrained(resume or base,dtype=torch.float32); assert json.load(open((resume or base)+"/chars.json"))==CHARS
        if keep and not resume: at=m.model.audio_tower; at.layers=nn.ModuleList([at.layers[i] for i in keep]); c=m.config.audio_config; c.num_hidden_layers=len(keep); c.layerdrop=0.
        return m
    m=AutoModelForCTC.from_pretrained(base,dtype=torch.float32); V=AutoProcessor.from_pretrained(base).tokenizer.get_vocab(); at=m.model.audio_tower; n=len(at.layers)
    k=sorted({round(i) for i in np.linspace(0,n-1,layers)}); at.layers=nn.ModuleList([at.layers[i] for i in k])
    h=nn.Linear(m.ctc_head.in_features,len(CHARS))
    with torch.no_grad():
        h.weight.copy_(m.ctc_head.weight.mean(0,keepdim=True).expand_as(h.weight)+torch.randn_like(h.weight)*.01); h.bias.fill_(float(m.ctc_head.bias.mean()))
        for i,c in enumerate(CHARS):
            j=0 if i==0 else V.get(c)
            if j is not None: h.weight[i]=m.ctc_head.weight[j]; h.bias[i]=m.ctc_head.bias[j]
    m.ctc_head=h; m.config.vocab_size=len(CHARS); m.config.audio_config.num_hidden_layers=len(k); m.config.audio_config.layerdrop=0. if layers<20 else .1
    return m
def outlen(m,mask,T): return m._get_output_attention_mask(mask,target_length=T).sum(-1)
def evaluate(m,val):
    m.eval(); FH={}; H=[]; V=sorted(val,key=lambda x:x["d"])
    with torch.inference_mode(),torch.autocast("cuda",torch.bfloat16):
        i=0
        while i<len(V):
            X=[]; n=max(1,min(12,int(50//V[min(i+11,len(V)-1)]["d"]))); B=V[i:i+n]; i+=n
            for x in B: k=x.get("p","pack"); h=FH[k] if k in FH else FH.setdefault(k,open(f"data/{k}.bin","rb")); h.seek(x["o"]); X.append((znorm(load(h.read(x["n"]))),x["t"]))
            x,k,_=collate(X); k=k.cuda(); g=m(input_values=x.cuda(),padding_mask=k).logits; L=outlen(m,k,g.shape[1]); g=g.argmax(-1).cpu(); H+=[decode(g[j,:L[j]].tolist()) for j in range(len(X))]
    m.train(); R={}
    for s in sorted({x["s"] for x in V}):
        I=[i for i,x in enumerate(V) if x["s"]==s]; r=[V[i]["t"] for i in I]; h=[H[i] for i in I]
        en=[(w,set(b.split())) for a,b in zip(r,h) for w in a.split() if re.fullmatch("[a-z]{2,}",w)]
        R[s]=dict(cer=round(100*cer(r,h),2),wer=round(100*wer(r,h),2),skel=round(100*cer([skel(x) for x in r],[skel(x) for x in h]),2),latin=round(100*sum(w in b for w,b in en)/max(1,len(en)),1))
    return R,[(V[i]["t"],H[i]) for i in range(0,len(V),max(1,len(V)//4))][:4]
if __name__=="__main__":
    a=p.parse_args(); os.makedirs(a.out,exist_ok=True); torch.manual_seed(a.seed); random.seed(a.seed) if a.seed else None
    if a.no_real: NB={}   # bank() then returns {} (falsy) in every forked data worker
    torch.cuda.set_per_process_memory_fraction(min(1.,a.vram*2**30/torch.cuda.mem_get_info()[1])); torch.backends.cuda.matmul.allow_tf32=True
    assert decode([0,5,5,0,5,3])==CHARS[5]*2+CHARS[3]
    R=[json.loads(l) for l in open("data/index.jsonl")]; val=[x for x in R if x["split"]=="val"]; tr=[x for x in R if x["split"]=="train"]
    val=[x for s in sorted({x["s"] for x in val}) for x in random.Random(0).sample([y for y in val if y["s"]==s],min(250,sum(y["s"]==s for y in val)))]
    last=f"{a.out}/last"; res=a.resume and os.path.exists(last+"/state.pt"); m=build(a.base,a.layers,last if res else None,json.loads(a.keep) if a.keep else None).cuda().train(); at=m.model.audio_tower
    for q in at.subsampling.conv_layers.parameters(): q.requires_grad=False
    def mask(mod,i,o):  # SpecAugment on encoder input
        if not m.training: return o
        x=o[0] if isinstance(o,tuple) else o; B,T,C=x.shape; k=torch.ones(B,T,1,device=x.device,dtype=x.dtype)
        for b in range(B):
            for _ in range(max(1,T//60)): s=random.randrange(T); k[b,s:s+random.randrange(3,16)]=0
        x=x*k; c=random.randrange(C-64); x=x.clone(); x[...,c:c+64]=0
        return (x,)+o[1:] if isinstance(o,tuple) else x
    at.subsampling.register_forward_hook(mask)
    tch=build(a.teacher,0).half().cuda().eval().requires_grad_(False) if a.teacher else None
    hd=list(m.ctc_head.parameters()); ids={id(q) for q in hd}; import bitsandbytes as bnb; opt=bnb.optim.AdamW8bit([dict(params=[q for q in m.parameters() if q.requires_grad and id(q) not in ids],lr=a.lr),dict(params=hd,lr=a.lr*3)],weight_decay=.01,betas=(.9,.98)) # 8-bit state: 24 layers must fit beside the TTS job
    warm=min(500,a.steps//10); sch=torch.optim.lr_scheduler.LambdaLR(opt,lambda s:min((s+1)/warm,.02+.98*.5*(1+math.cos(math.pi*min(1,s/a.steps)))))
    step=0;best=1e9;bad=0
    if res: s=torch.load(last+"/state.pt",map_location="cuda"); opt.load_state_dict(s["opt"]); sch.load_state_dict(s["sch"]); step,best,bad=s["step"],s["best"],s["bad"]
    hr={s:round(sum(x["d"] for x in tr if x["s"]==s)/3600,1) for s in {x["s"] for x in tr}}
    print("params M",round(sum(q.numel() for q in m.parameters())/1e6,1),"train h",hr,"val",len(val),"vocab",len(CHARS),flush=True)
    it=iter(torch.utils.data.DataLoader(Stream(tr,a.sec,a.casual,step+1+7919*a.seed),batch_size=None,num_workers=10,prefetch_factor=6,pin_memory=True)); t0=time.time();hs=0;ls=[]
    def save(d,state=False):
        m.save_pretrained(d,state_dict=None if state else {k:v.half() for k,v in m.state_dict().items()}); json.dump(CHARS,open(d+"/chars.json","w"),ensure_ascii=False)
        if state: torch.save(dict(opt=opt.state_dict(),sch=sch.state_dict(),step=step,best=best,bad=bad),d+"/state.pt")
    def fb(x,k,Y,w,depth=0):
        "forward+backward; on OOM (the GPU is shared) halve the batch and retry"
        try:
            k2=k.cuda(non_blocking=True)
            with torch.autocast("cuda",torch.bfloat16): g=m(input_values=x.cuda(non_blocking=True),padding_mask=k2).logits
            loss=F.ctc_loss(g.float().log_softmax(-1).transpose(0,1),torch.tensor(sum(Y,[])).cuda(),outlen(m,k2,g.shape[1]),torch.tensor([len(y) for y in Y]).cuda(),blank=0,zero_infinity=True,reduction="mean")
            if tch is not None:  # frame-level distillation; the teacher sees the same audio without SpecAugment
                with torch.no_grad(): q=tch(input_values=x.cuda().half(),padding_mask=k2).logits.float().log_softmax(-1)
                fm=m._get_output_attention_mask(k2,target_length=g.shape[1]); loss=.5*loss+2*F.kl_div(g.float().log_softmax(-1)[fm],q[fm],log_target=True,reduction="batchmean")
            (loss*w).backward(); return loss.detach()
        except torch.OutOfMemoryError:
            if depth>3: raise
        g=loss=None; torch.cuda.empty_cache(); print("OOM split",tuple(x.shape),flush=True)
        if len(Y)==1: time.sleep(20); return fb(x,k,Y,w,depth+1)
        h=len(Y)//2; return (fb(x[:h],k[:h],Y[:h],w*h/len(Y),depth+1)*h+fb(x[h:],k[h:],Y[h:],w*(1-h/len(Y)),depth+1)*(len(Y)-h))/len(Y)
    while step<a.steps:
        for _ in range(a.accum):
            x,k,t=next(it); ls.append(fb(x,k,[encode(y) for y in t],1/a.accum)); hs+=float(k.sum())/SR
        gn=torch.nn.utils.clip_grad_norm_(m.parameters(),1.); 
        if torch.isfinite(gn): opt.step()
        opt.zero_grad(set_to_none=True); sch.step(); step+=1
        if step%(10 if a.steps<=200 else 100)==0:
            e=time.time()-t0; print(f"step {step} loss {torch.stack(ls).mean():.3f} gn {gn:.2f} lr {sch.get_last_lr()[0]:.1e} {e/(10 if a.steps<=200 else 100):.3f}s/step {hs/e:.0f}x realtime vram {torch.cuda.max_memory_allocated()/2**30:.1f}G",flush=True); t0=time.time();hs=0;ls=[]
        if step%a.eval==0 or step==a.steps:
            R,ex=evaluate(m,val); score=sum(v["cer"]+v["skel"] for v in R.values())/len(R); bad=0 if score<best else bad+1
            print("EVAL",step,round(score,2),json.dumps(R),flush=True); [print("   R",r,"\n   H",h) for r,h in ex[:3]]
            if score<best: best=score; save(a.out+"/best")
            if a.steps>200: save(last,True)
            if bad>=a.patience: print("EARLY STOP: no improvement",flush=True); break
            t0=time.time();hs=0;ls=[]
    print("TRAINDONE best",best)
