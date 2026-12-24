"""subset.py bin [START]|idx: part of /workspace/stt/data/pack.bin for the new training server. bin -> the audio bytes on stdout; idx -> the matching index (same order, new offsets). Deterministic."""
import json,sys,random
R=[json.loads(l) for l in open("/workspace/stt/data/index.jsonl")]
slr=[x for x in R if x["s"]=="slr" and x["split"]=="train"]; random.Random(0).shuffle(slr); keep=[];h=0
for x in slr:
    if h>=80*3600: break
    keep.append(x); h+=x["d"]
K=[x for x in R if x["s"]!="slr" or x["split"]!="train"]+keep; K.sort(key=lambda x:x["o"])
if sys.argv[1]=="bin":   # bin START: resume from byte START of the new pack
    f=open("/workspace/stt/data/pack.bin","rb"); o=sys.stdout.buffer; start=int(sys.argv[2]) if len(sys.argv)>2 else 0; pos=0
    for x in K:
        if pos+x["n"]>start: f.seek(x["o"]+max(0,start-pos)); o.write(f.read(x["n"]-max(0,start-pos)))
        pos+=x["n"]
else:
    off=0
    for x in K: print(json.dumps({**x,"o":off},ensure_ascii=False)); off+=x["n"]
