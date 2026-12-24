"""noisy_test.py: hard copies of the 239 human-checked test clips -> testset_noisy/ + manifest_noisy.jsonl (set = kind of damage).
Noise, music, chatter and room echoes come from MUSAN / OpenSLR 28; files whose name hash %5==0 are kept for tests only (split.json), so training never hears them."""
import json,glob,os,hashlib,random,subprocess,tempfile,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt
N="/workspace/stt/noise"; os.chdir("/workspace/stt"); SR=16000
def files(p): return sorted(glob.glob(f"{N}/{p}",recursive=True))
K=dict(noise=files("musan/noise/**/*.wav"),music=files("musan/music/**/*.wav"),speech=files("musan/speech/**/*.wav"),
       rir=[f for f in files("RIRS_NOISES/real_rirs_isotropic_noises/*.wav") if "rir" in os.path.basename(f).lower()],point=files("RIRS_NOISES/pointsource_noises/*.wav"))
test=lambda f:int(hashlib.md5(os.path.basename(f).encode()).hexdigest(),16)%5==0
split={s:{k:[f for f in v if test(f)==(s=="test")] for k,v in K.items()} for s in("test","train")}
json.dump(split,open(f"{N}/split.json","w"),indent=0); print({k:(len(split["test"][k]),len(split["train"][k])) for k in K})
assert all(split["test"][k] for k in K)
def load(f,n=None,rng=None):
    a,sr=sf.read(f,dtype="float32",always_2d=True); a=a[:,0]
    if sr!=SR: a=np.interp(np.arange(0,len(a),sr/SR),np.arange(len(a)),a).astype("f4")
    if n is None: return a
    if len(a)<n: a=np.tile(a,n//len(a)+1)
    s=rng.integers(0,len(a)-n+1); return a[s:s+n]
pw=lambda a:np.mean(a**2)+1e-10
def add(x,nz,snr): return x+nz*np.sqrt(pw(x)/(pw(nz)*10**(snr/10)))
def room(x,f,wet=1.):
    h=load(f); h=h[int(np.argmax(np.abs(h))):][:SR]; h=h/np.sqrt(pw(h)*len(h)); y=fftconvolve(x,h)[:len(x)]; y*=np.sqrt(pw(x)/pw(y)); return wet*y+(1-wet)*x
def codec(x,args,sr,ext="mka"):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav",x,SR); subprocess.run(["ffmpeg","-v","error","-y","-i",f"{d}/i.wav","-ar",str(sr),*args,f"{d}/o.{ext}"],check=True)
        return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{d}/o.{ext}","-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout,"f4").copy()
def agc(x,rng): x=x*10**(rng.uniform(-6,6)/20); x=np.tanh(2.5*x/ (np.max(np.abs(x))+1e-6))/np.tanh(2.5); return (.7*x).astype("f4")
T=split["test"]
def make(kind,x,rng):
    n=len(x); pick=lambda k:T[k][rng.integers(len(T[k]))]
    if kind=="noise10": return add(x,load(pick("noise"),n,rng),10)
    if kind=="music10": return add(x,load(pick("music"),n,rng),10)
    if kind=="babble10": return add(x,sum(load(pick("speech"),n,rng) for _ in range(4)),10)
    if kind=="room": return add(room(x,pick("rir")),load(pick("point"),n,rng),15)
    if kind=="webcam":
        y=room(x,pick("rir"),.5); y=sosfilt(butter(4,[120,7000],"bandpass",fs=SR,output="sos"),y); y=add(y,load(pick("point" if rng.random()<.5 else "noise"),n,rng),20)
        return agc(codec(y.astype("f4"),["-c:a","libopus","-b:a","20k"],16000),rng)
    if kind=="phone":
        y=add(x,load(pick("noise"),n,rng),18); return agc(codec(y.astype("f4"),["-c:a","libgsm"],8000,"gsm"),rng)
KINDS=["noise10","music10","babble10","room","webcam","phone"]
rows=[json.loads(l) for l in open("testset/manifest.jsonl")]; os.makedirs("testset_noisy",exist_ok=True); out=[]
for r in rows:
    x,_=sf.read(r["path"],dtype="float32")
    for k in KINDS:
        rng=np.random.default_rng(int(hashlib.md5((k+r["path"]).encode()).hexdigest()[:8],16)); y=make(k,x,rng)[:len(x)]
        assert len(y)>=len(x)-SR//10 and np.isfinite(y).all() and np.abs(y).max()>0,(k,r["path"])
        p=f"/workspace/stt/testset_noisy/{k}__{os.path.basename(r['path'])}"; sf.write(p,np.clip(y,-1,1),SR)
        out.append({**r,"set":k,"orig_set":r["set"],"path":p})
with open("testset/manifest_noisy.jsonl","w") as f: f.writelines(json.dumps(o,ensure_ascii=False)+"\n" for o in out)
print("built",len(out),{k:sum(o["set"]==k for o in out) for k in KINDS})
