"""score_cpu_others.py: CER/WER of each CPU timing run in results/speed/cpu_others.json on SiWild, so a speed figure is never reported for a build
that transcribes worse than its GPU run. Hyps are in manifest order (speed_cpu_others.py)."""
import json, sys
from norm import norm
from rapidfuzz.distance import Levenshtein
M = [json.loads(l) for l in open("ytnoisy/manifest.jsonl", encoding="utf8")]
D = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "results/speed/cpu_others.json", encoding="utf8"))
for name, v in D.items():
    assert len(v["hyps"]) == len(M), name
    R, H = [norm(m["text"]) for m in M], [norm(h) for h in v["hyps"]]
    cer = 100 * sum(Levenshtein.distance(r, h) for r, h in zip(R, H)) / sum(map(len, R))
    wer = 100 * sum(Levenshtein.distance(r.split(), h.split()) for r, h in zip(R, H)) / sum(len(r.split()) for r in R)
    long = sum(len(h) > 2 * len(r) + 20 for r, h in zip(R, H))
    v.update(cer=round(cer, 2), wer=round(wer, 2))
    print(f"{name:40s} RTF {v['rtf']:.3f}  CER {cer:5.1f}  WER {wer:5.1f}  outputs >2x reference length: {long}")
json.dump(D, open(sys.argv[1] if len(sys.argv) > 1 else "results/speed/cpu_others.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
