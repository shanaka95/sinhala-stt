"""lm_filter.py: drop language-model sentences sharing 5 words in a row with the new validation texts (parliament 'val', podcast held-out videos)."""
import json,sys; sys.path.insert(0,"/workspace/stt"); from norm import norm
grams=lambda w:{" ".join(w[i:i+5]) for i in range(len(w)-4)}
D="/workspace/stt/data2"; held=[json.loads(l)["t"] for l in open(D+"/extra.jsonl") if '"split": "val"' in l]
BAN=set().union(*(grams(norm(t).split()) for t in held)); n=k=0
with open(D+"/lm/corpus.txt",encoding="utf8") as f, open(D+"/lm/corpus2.txt","w",encoding="utf8") as o:
    for l in f:
        n+=1
        if grams(l.split())&BAN: k+=1; continue
        o.write(l)
print("held-out texts",len(held),"lines",n,"dropped",k)
