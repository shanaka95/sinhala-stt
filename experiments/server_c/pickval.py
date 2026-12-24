import pyarrow.parquet as pq,json,glob,collections,random
c=collections.Counter()
for p in sorted(glob.glob("data/slr52/*.parquet")):
    t=pq.read_table(p,columns=["speaker_id","duration"])
    for s,d in zip(*t.to_pydict().values()): c[str(s)]+=d/3600
print(len(c),sum(c.values()),list(c)[:3]); t=pq.ParquetFile(p).read_row_group(0).to_pylist()[0]; print(t["audio"]["path"],t["audio"]["bytes"][:4],t["text"])
bs={s.split("_")[1] for i in(0,1) for s in pq.read_table(glob.glob(f"hf/hub/datasets--heymeowcat*/snapshots/*/data/read-0000{i}*")[0],columns=["speaker"])["speaker"].to_pylist()}
L=sorted(s for s in c if s not in bs and .05<c[s]<.3); V=random.Random(0).sample(L,6); print(len(bs),len(bs&set(c)),V,sum(c[v] for v in V)); json.dump(V,open("data/valspk.json","w"))
