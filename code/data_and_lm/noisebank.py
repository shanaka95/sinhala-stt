"""noisebank.py: training-only noise (split.json 'train', never the test files) -> noisebank.npz: 16 kHz int16 pieces for noise, music, babble voices, point sources, and room echoes."""
import json,numpy as np,soundfile as sf,random
S=json.load(open("/workspace/stt/noise/split.json"))["train"]; r=random.Random(0); SR=16000
def load(f,sec):
    a,sr=sf.read(f,dtype="float32",always_2d=True); a=a[:,0]
    if sr!=SR: a=np.interp(np.arange(0,len(a),sr/SR),np.arange(len(a)),a).astype("f4")
    if len(a)>sec*SR: s=r.randrange(len(a)-sec*SR); a=a[s:s+sec*SR]
    return a/(np.abs(a).max()+1e-6)
import glob
sim=sorted(glob.glob("/workspace/stt/noise/RIRS_NOISES/simulated_rirs/*/*/*.wav")); r.shuffle(sim)
K=dict(noise=(S["noise"],20),music=(r.sample(S["music"],250),20),speech=(S["speech"],20),point=(S["point"],10),rir=(S["rir"]+sim[:800],1))
out={}
for k,(F,sec) in K.items():
    P=[load(f,sec) for f in F]; P=[p for p in P if len(p)>(SR//20 if k=="rir" else SR)]
    out[k]=np.concatenate(P).__mul__(32767).astype("i2"); out[k+"_off"]=np.cumsum([0]+[len(p) for p in P]); print(k,len(P),round(len(out[k])/SR/60,1),"min",flush=True)
np.savez("/workspace/stt/noisebank.npz",**out); print("BANKDONE")
