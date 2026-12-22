"""How much of each test set's text the word-model corpus already contains: exact sentence lines and 5-word runs (the filter rule used when the corpus was built)."""
import json, sys, collections
sys.path.insert(0, "."); from norm import norm
grams = lambda w: {" ".join(w[i:i+5]) for i in range(len(w) - 4)}
rows = [json.loads(l) for l in open("pub_manifest.jsonl")] + [dict(r, set="siwild") for r in map(json.loads, open("ytnoisy/manifest.jsonl"))] + [json.loads(l) for l in open("indep_manifest.jsonl")]
T = [(r["set"], norm(r["text"])) for r in rows]
G = {}; [G.setdefault(g, set()).add(i) for i, (_, t) in enumerate(T) for g in grams(t.split())]
S = {t: i for i, (_, t) in enumerate(T)}
hitg, hits = set(), set()
with open(sys.argv[1], encoding="utf8") as f:
    for l in f:
        l = l.rstrip("\n")
        if l in S: hits.add(S[l])
        w = l.split()
        for i in range(len(w) - 4):
            g = " ".join(w[i:i+5])
            if g in G: hitg |= G[g]
by = collections.defaultdict(lambda: [0, 0, 0, 0])
for i, (s, t) in enumerate(T):
    b = by[s]; b[0] += 1; b[1] += i in hits; b[2] += i in hitg; b[3] += len(t.split()) >= 5
out = {s: dict(n=b[0], exact_line_in_corpus=b[1], shares_5gram=b[2], has_5plus_words=b[3]) for s, b in by.items()}
json.dump(dict(out=out, exact_ids=sorted(hits), gram_ids=sorted(hitg), order=[[r["set"], r["path"].split("/")[-1]] for r in rows]), open("checks/lm_overlap.json", "w"))
print(json.dumps(out, indent=1))
