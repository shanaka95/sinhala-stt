# python prune.py <24-layer run dir> <n>: greedily drops the layers that hurt CTC loss least on 60 TRAINING clips -> keep.json
import sys,json,random
from train import *
d,n=sys.argv[1],int(sys.argv[2]); torch.cuda.set_per_process_memory_fraction(.3)
R=[x for x in (json.loads(l) for l in open("data/index.jsonl")) if x["split"]=="train" and x["d"]<12]; f=open("data/pack.bin","rb"); D=[]
for s in("yt","cs","slr","omni"): D+=random.Random(2).sample([x for x in R if x["s"]==s],15)
D=sorted(D,key=lambda x:x["d"]); B=[]
for i in range(0,len(D),4):
    X=[]
    for x in D[i:i+4]: f.seek(x["o"]); X.append((znorm(load(f.read(x["n"]))),x["t"]))
    B.append(collate(X))
m=build(d,0).cuda().eval(); at=m.model.audio_tower; full=list(at.layers)
def loss(keep):
    at.layers=nn.ModuleList([full[i] for i in keep]); m.config.audio_config.num_hidden_layers=len(keep); t=c=0
    with torch.inference_mode(),torch.autocast("cuda",torch.bfloat16):
        for x,k,T in B:
            k=k.cuda(); g=m(input_values=x.cuda(),padding_mask=k).logits; Y=[encode(y) for y in T]; c+=sum(map(len,Y))
            t+=float(F.ctc_loss(g.float().log_softmax(-1).transpose(0,1),torch.tensor(sum(Y,[])).cuda(),outlen(m,k,g.shape[1]),torch.tensor([len(y) for y in Y]).cuda(),blank=0,reduction="sum"))
    return t/c
keep=list(range(len(full))); print("full",round(loss(keep),3),"even12",round(loss(sorted({round(i) for i in np.linspace(0,len(full)-1,12)})),3),flush=True)
while len(keep)>n:
    b=min((loss([j for j in keep if j!=i]),i) for i in keep); keep.remove(b[1]); print(len(keep),round(b[0],3),"dropped",b[1],flush=True)
json.dump(keep,open(d+"/keep.json","w")); print("KEEP",keep)
