"""lm_eval.py RUN [LM]: plain reading vs. beam search with the word language model.
Tunes the LM weight (alpha) and word bonus (beta) on held-out parliament + podcast clips (data2/extra 'val'), then scores the 239 human-checked test clips clean and in six damaged forms."""
import io,json,sys,os,itertools,numpy as np,soundfile as sf,torch,librosa
sys.path.insert(0,"/workspace/stt"); from train import CHARS,decode,znorm; from norm import norm; from jiwer import cer,wer
from multiprocessing import Pool
run=sys.argv[1]; LM=sys.argv[2] if len(sys.argv)>2 else "/workspace/stt/data2/lm/lm4.bin"; D="/workspace/stt/data2"
from transformers import AutoModelForCTC
m=AutoModelForCTC.from_pretrained(run,dtype=torch.float16).cuda().eval()
def logits(a):
    with torch.inference_mode(): return m(input_values=torch.from_numpy(znorm(a).astype("f4"))[None,None].cuda().half()).logits[0].float().log_softmax(-1).cpu().numpy()
E=[json.loads(l) for l in open(D+"/extra.jsonl")]; V=[x for x in E if x["split"]=="val"]; V=[x for s in("parl","pod") for x in [y for y in V if y["s"]==s][:120]]
f=open(D+"/extra.bin","rb")
def rd(x): f.seek(x["o"]); return sf.read(io.BytesIO(f.read(x["n"])),dtype="float32")[0]
tune=[(logits(rd(x)),x["t"]) for x in V]
sets={}
for man in("/workspace/stt/testset/manifest.jsonl","/workspace/stt/testset/manifest_noisy.jsonl"):
    for r in map(json.loads,open(man)): sets.setdefault(r["set"],[]).append((logits(librosa.load(r["path"],sr=16000)[0]),r["text"]))
print("logits ready",len(tune),{k:len(v) for k,v in sets.items()},flush=True)
labels=["","\u2047"]+CHARS[2:]; UNI=[w.strip() for w in open(D+"/lm/unigrams.txt",encoding="utf8")]
DEC=[]
def dec(args):
    "one decoder (one copy of the LM) per worker; only its weights change between settings"
    (al,be),L=args
    if not DEC:
        from pyctcdecode import build_ctcdecoder; DEC.append(build_ctcdecoder(labels,LM,UNI,alpha=al,beta=be))
    DEC[0].reset_params(alpha=al,beta=be); return DEC[0].decode(L,beam_width=48).replace("\u2047","")
def score(pairs,hyps):
    R=[norm(t) for _,t in pairs]; H=[norm(h) for h in hyps]; return round(100*cer(R,H),1),round(100*wer(R,H),1)
greedy=lambda P:[decode(L.argmax(-1).tolist()) for L,_ in P]
with Pool(6) as pool:
    best=None
    for ab in itertools.product([.4,.5,.6,.7],[0.,.5,1.,1.5]):
        c,w=score(tune,pool.map(dec,[(ab,L) for L,_ in tune])); print("tune",ab,"cer",c,"wer",w,flush=True)
        if best is None or c+w<best[0]: best=(c+w,ab)
    ab=best[1]; print("BEST",ab,"greedy on tune",score(tune,greedy(tune)),flush=True)
    out={}
    for k,P in sets.items():
        out[k]=dict(greedy=score(P,greedy(P)),lm=score(P,pool.map(dec,[(ab,L) for L,_ in P]))); print("SET",k,"(letters%, words%) plain",out[k]["greedy"],"with LM",out[k]["lm"],flush=True)
json.dump(dict(run=run,lm=LM,alpha_beta=ab,sets=out),open(f"/workspace/stt/lm_eval_{os.path.basename(os.path.dirname(run.rstrip('/')))}.json","w"),indent=1); print("LMEVALDONE")
