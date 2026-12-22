"""build_extra.py: new training sources -> data2/extra.bin (16 kHz FLAC) + data2/extra.jsonl (o,n,t,d,s,split), same format as data/pack.bin.
parl  : Sri Lankan parliament (WorldSpeech, CC BY-NC 4.0); label = the matching stretch of the official record, kept when it differs from our model's hearing by <= 30% of letters (spaces ignored). WorldSpeech 'test' clips -> validation.
pod   : podcast/vlog clips from the voice work; label = Whisper (SPEAK-ASR medium) text, kept when Whisper and our CTC model differ by <= 15%. Six whole videos -> validation only.
yodas : YODAS2 si000 YouTube segments with uploaded Sinhala subtitles (CC BY 3.0); label = subtitle, kept when it differs from our model's hearing by <= 30%.
Also writes heldout_pod.jsonl (validation texts, kept out of the language model)."""
import io,json,re,sys,glob,hashlib,tarfile,numpy as np,soundfile as sf,librosa,torch
sys.path.insert(0,"/workspace/stt"); from norm import norm; from jiwer import cer; from train import decode,znorm,collate,CHARS
from parl_align import span
D="/workspace/stt/data2"; OK=set(CHARS[2:]); B=open(D+"/extra.bin","wb"); J=open(D+"/extra.jsonl","w",encoding="utf8"); H=open(D+"/heldout_pod.jsonl","w",encoding="utf8"); N={}
ns=lambda t:t.replace(" ","")
def put(a,t,s,split):
    t=norm(t)
    if not t or not set(t)<=OK or not (1<=len(a)/16000<=30): return
    o=io.BytesIO(); sf.write(o,a,16000,format="FLAC",subtype="PCM_16"); b=o.getvalue(); J.write(json.dumps(dict(o=B.tell(),n=len(b),t=t,d=round(len(a)/16000,2),s=s,split=split),ensure_ascii=False)+"\n"); B.write(b)
    k=(s,split); N[k]=N.get(k,0)+len(a)/16000
    if s=="pod" and split=="val": H.write(json.dumps(dict(t=t),ensure_ascii=False)+"\n")
# parliament
P=open(D+"/parl.bin","rb")
for l in open(D+"/parl.jsonl"):
    r=json.loads(l)
    if not r["t"] or not r["hyp"]: continue
    t=span(r["t"],r["hyp"])
    if cer(ns(t),ns(r["hyp"]))>.30: continue
    P.seek(r["o"]); a,_=sf.read(io.BytesIO(P.read(r["n"])),dtype="float32"); put(a,t,"parl","val" if r["split"]=="test" else "train")
print("parl",{k:round(v/3600,1) for k,v in N.items()},flush=True)
# podcasts
R=[json.loads(l) for l in open("/workspace/talk/pod/asr.jsonl")]; vids=sorted({r["id"].rsplit("_",1)[0] for r in R},key=lambda v:hashlib.md5(v.encode()).hexdigest()); val=set(vids[:6])
for r in R:
    if r.get("differ",1)>.15 or not r.get("whisper"): continue
    a,_=librosa.load(f"/workspace/talk/pod/clips/{r['id']}.flac",sr=16000); put(a,r["whisper"],"pod","val" if r["id"].rsplit("_",1)[0] in val else "train")
print("pod",{k:round(v/3600,1) for k,v in N.items()},"held-out videos",sorted(val),flush=True)
# YODAS2: segments with Sinhala subtitles, checked by our model
from transformers import AutoModelForCTC
m=AutoModelForCTC.from_pretrained("/workspace/stt/runs/teacher24/best",dtype=torch.float16).cuda().eval()
def asr(a):
    x,k,_=collate([(znorm(a),"")]); k=k.cuda()
    with torch.inference_mode(): g=m(input_values=x.cuda().half(),padding_mask=k).logits
    return decode(g[0].argmax(-1).cpu().tolist())
Y=D+"/yodas/data/si000"
for i in range(8):
    T={}
    for v in json.load(open(f"{Y}/text/{i:08d}.json")):
        for k,t in v["text"].items():
            if len(re.findall("[\u0d80-\u0dff]",t))>=.8*max(1,len(re.sub(r"\W","",t))): T.setdefault(v["audio_id"],[]).append((int(k.split("-")[-2])/100,int(k.split("-")[-1])/100,t))
    with tarfile.open(f"{Y}/audio/{i:08d}.tar.gz") as tf:
        for mem in tf:
            vid=mem.name.split("/")[-1].rsplit(".",1)[0]
            if vid not in T: continue
            w,sr=sf.read(io.BytesIO(tf.extractfile(mem).read()),dtype="float32",always_2d=True); w=librosa.resample(w.mean(1),orig_sr=sr,target_sr=16000) if sr!=16000 else w.mean(1)
            for s0,s1,t in T[vid]:
                a=w[int(s0*16000):int(s1*16000)]
                if len(a)<16000: continue
                if cer(ns(norm(t)) or "x",ns(asr(a)))<=.30: put(a,t,"yodas","train")
    print("yodas shard",i,{k:round(v/3600,1) for k,v in N.items()},flush=True)
print("EXTRADONE",{k:round(v/3600,2) for k,v in N.items()})
