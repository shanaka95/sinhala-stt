"""segments.py OUT.json: accuracy when audio is cut into short segments, as a live service would do to return text soon after each pause.
transcribe.py cuts audio longer than LONGEST at the quietest 0.2 s between LONGEST/2 and LONGEST; we vary LONGEST (2, 3, 5, 8 s; 20 s is
the shipped setting) and score the 24-layer int8 model on CPU, with and without the word model, on SiWild, bank and SVAB.
With segments of at most L seconds, text for a segment is ready one recognition time after the segment ends."""
import sys, os, json, collections
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import transcribe as T
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "eval_lm.py"), encoding="utf8").read().split("\nrows = ")[0])   # eval_lm.py's path mapping and scoring (it runs on import, so take its definitions only)
rows = [json.loads(l) for l in open("indep_manifest.jsonl", encoding="utf8")] + [json.loads(l) for l in open("ytnoisy/manifest.jsonl", encoding="utf8")]
words, out = T.WORDS, {}
for L in (2, 3, 5, 8, 20):
    T.LONGEST = L * 16000
    for lm in (True, False):
        T.WORDS = words if lm else None; E, N, hyps = collections.Counter(), collections.Counter(), []
        for r in rows:
            h, ref = norm(T.transcribe(local(r["path"]))), norm(r["text"]); hyps.append(h); E[r["set"]] += ed(ref, h); N[r["set"]] += len(ref)
        out[f"{L}s{'+LM' if lm else ''}"] = dict(max_segment_s=L, lm=lm, cer={k: round(100 * E[k] / N[k], 2) for k in N}, hyps=hyps)
        print(L, lm, out[f"{L}s{'+LM' if lm else ''}"]["cer"], flush=True)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False)
