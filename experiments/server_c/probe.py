# zero-step sanity: how good is the model right after the head swap, for different kept-layer sets?
import sys,json,random,torch,torch.nn as nn,torch.nn.functional as F
from train import *
torch.cuda.set_per_process_memory_fraction(.4)
R=[json.loads(l) for l in open("data/index.jsonl")]; val=[x for x in R if x["split"]=="val"]; V=sum((random.Random(1).sample([y for y in val if y["s"]==s],40) for s in("yt","cs","slr")),[])
m=build("hf-audio/omniasr-ctc-300m-v2",24).cuda().eval(); at=m.model.audio_tower; full=list(at.layers); f=open("data/pack.bin","rb"); D=[]
for x in sorted(V,key=lambda x:x["d"]): f.seek(x["o"]); D.append((znorm(load(f.read(x["n"]))),x["t"]))
def loss(keep):
    at.layers=nn.ModuleList([full[i] for i in keep]); m.config.audio_config.num_hidden_layers=len(keep); t=n=0
    with torch.inference_mode(),torch.autocast("cuda",torch.bfloat16):
        for i in range(0,len(D),8):
            x,k,T=collate(D[i:i+8]); k=k.cuda(); g=m(input_values=x.cuda(),padding_mask=k).logits; Y=[encode(y) for y in T]
            t+=float(F.ctc_loss(g.float().log_softmax(-1).transpose(0,1),torch.tensor(sum(Y,[])).cuda(),outlen(m,k,g.shape[1]),torch.tensor([len(y) for y in Y]).cuda(),blank=0,reduction="sum")); n+=sum(map(len,Y))
    return t/n
print("full",round(loss(range(24)),3)); at.layers=nn.ModuleList(full); print(evaluate(m,V)[0],flush=True); m.eval()
for nme,k in dict(even12=sorted({round(i) for i in np.linspace(0,23,12)}),even16=sorted({round(i) for i in np.linspace(0,23,16)}),first12=range(12),last12=range(12,24)).items(): print(nme,round(loss(list(k)),3),flush=True)
keep=list(range(24))
while len(keep)>8:  # greedy: drop the layer whose removal hurts least
    b=min(((loss([j for j in keep if j!=i]),i) for i in keep)); keep.remove(b[1]); print(len(keep),"loss",round(b[0],3),"dropped",b[1],keep,flush=True)
