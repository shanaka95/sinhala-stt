"""merge_index.py: data/index.jsonl = earlier subset (pack.bin) + new sources (extra.bin, rows marked p=extra); checks every row lies inside its file."""
import json,os
A=[json.loads(l) for l in open("data/index_a.jsonl")]; E=[{**json.loads(l),"p":"extra"} for l in open("data/extra.jsonl")]
for R,f in((A,"data/pack.bin"),(E,"data/extra.bin")): assert max(x["o"]+x["n"] for x in R)==os.path.getsize(f),f
with open("data/index.jsonl","w") as o: o.writelines(json.dumps(x,ensure_ascii=False)+"\n" for x in A+E)
h={}
for x in A+E: h[(x["s"],x["split"])]=h.get((x["s"],x["split"]),0)+x["d"]/3600
print({f"{k[0]}/{k[1]}":round(v,1) for k,v in sorted(h.items())})
