"""parl_align.py [IN OUT]: for each parliament clip, the stretch of the official record that matches what our model heard (whole words), and the letter error between them on that stretch."""
import json,sys,numpy as np
from rapidfuzz import fuzz; from jiwer import cer
def span(t,h):
    a=fuzz.partial_ratio_alignment(h,t) if len(h)<=len(t) else None
    if a is None: return t
    s,e=a.dest_start,a.dest_end
    s=t.rfind(" ",0,s)+1; e2=t.find(" ",e); e=len(t) if e2<0 else e2   # widen to whole words
    return t[s:e]
assert span("අ ආ ඉ ඊ උ","ආ ඉ ඊ")=="ආ ඉ ඊ"
if __name__=="__main__":
    I,O=sys.argv[1:3]; R=[json.loads(l) for l in open(I)]
    with open(O,"w",encoding="utf8") as f:
        for r in R:
            t=span(r["t"],r["hyp"]) if r["t"] and r["hyp"] else ""; r["ta"]=t; r["cera"]=round(cer(t,r["hyp"]),3) if t else 1.; f.write(json.dumps(r,ensure_ascii=False)+"\n")
    R=[json.loads(l) for l in open(O)]; R=[r for r in R if r["split"]=="train"]; c=np.array([r["cera"] for r in R]); d=np.array([r["d"] for r in R])
    print(len(R),"train clips",round(d.sum()/3600,1),"h"); [print(" matched stretch, letters differ <=",k,round(d[c<=k].sum()/3600,1),"h") for k in(.1,.15,.2,.25,.3)]
    x=sorted(R,key=lambda r:abs(r["cera"]-.15))[0]; print("REC",x["ta"][:250]); print("HYP",x["hyp"][:250])
