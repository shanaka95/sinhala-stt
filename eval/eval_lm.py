"""eval_lm.py MANIFEST OUT.json: our shipped system on CPU (int8 ONNX), with and without the word model; previous 12-layer model with the word model.
Manifest rows as in bench.py; their /workspace/stt/ paths are mapped to this folder. Scoring: bench.py's norm + character error rate."""
import sys, json, re, unicodedata, collections, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import transcribe as T
LOCAL = {"/workspace/stt/indep/bank/": "raw/bank/sinhala-bank-audio/", "/workspace/stt/indep/svab/": None, "/workspace/stt/ytnoisy/": "ytnoisy/clips/"}
SVAB = {os.path.basename(json.loads(l)["audio_path"]): "raw/svab/" + json.loads(l)["audio_path"] for l in open("raw/svab/data/manifests/audio_manifest.jsonl")}
def local(p):
    for k, v in LOCAL.items():
        if p.startswith(k): return SVAB[os.path.basename(p)] if v is None else v + os.path.basename(p)
    return p
def norm(s):
    s = unicodedata.normalize("NFC", s or "").lower(); s = re.sub("[\u200b-\u200d\ufeff]", "", s)
    return " ".join("".join(c if unicodedata.category(c)[0] in "LMN" else " " for c in s).split())
def ed(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        c = [i]
        for j, y in enumerate(b, 1): c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (x != y)))
        p = c
    return p[-1]
assert ed("kitten", "sitting") == 3 and norm("ප්\u200dරධාන, OK!") == "ප්රධාන ok"
rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf8")]
prev, words = T.load(T.HERE), T.WORDS
out = {}
for name, (m, w) in {"ours-int8+LM": (T.OURS, words), "ours-int8": (T.OURS, None), "ours12-int8+LM": (prev, words)}.items():
    T.WORDS = w; E, N, W, NW, hyps = collections.Counter(), collections.Counter(), collections.Counter(), collections.Counter(), []
    for r in rows:
        h, ref = norm(T.transcribe(local(r["path"]), m)), norm(r["text"]); hyps.append(h)
        E[r["set"]] += ed(ref, h); N[r["set"]] += len(ref); W[r["set"]] += ed(ref.split(), h.split()); NW[r["set"]] += len(ref.split())
    out[name] = dict(sets={k: dict(cer=round(100 * E[k] / N[k], 1), wer=round(100 * W[k] / NW[k], 1)) for k in N}, hyps=hyps)
    print(name, out[name]["sets"], flush=True)
json.dump(out, open(sys.argv[2], "w", encoding="utf8"), ensure_ascii=False, indent=0)
