"""make_pass2.py: second-pass (adjudication) items for the noisy set -> ytnoisy/pass2_items.json.
Each clip shows the verified transcript and three systems' outputs, unnamed and in a per-clip random order (ours+LM, SPEAK-ASR Whisper,
janiduchamika XLS-R+LM), with the words that differ from the transcript marked, so every system gets the same second look."""
import json, random, difflib, re, unicodedata
def norm(s): s = unicodedata.normalize("NFC", s).lower(); s = re.sub("[\u200b-\u200d\ufeff]", "", s); return " ".join("".join(c if unicodedata.category(c)[0] in "LMN" else " " for c in s).split())
rows = [json.loads(l) for l in open("ytnoisy/manifest.jsonl", encoding="utf8")]
ids = [r["path"].rsplit("/", 1)[1][:-4] for r in rows]
sw = json.load(open("results/results_siwild.json")); lm = json.load(open("results/results_lm_siwild.json"))
speak = dict((f[:-4], t) for f, t in sw["SPEAK-ASR/whisper-si-exp-10-medium-all"]["hyps"])
sys_h = {"ours": lm["own-t2+LM"]["hyps"], "speak": [speak[i] for i in ids], "janidu": lm["janiduchamika+LM"]["hyps"]}
def marks(ref, hyp):
    """hyp words as [word, differs]; and the set of ref word positions this hyp disagrees with."""
    a, b = norm(ref).split(), norm(hyp).split(); out, bad = [], set()
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        out += [[w, op != "equal"] for w in b[j1:j2]]; bad |= set(range(i1, i2)) if op != "equal" else set()
        if op == "delete": out.append(["∅", True])
    return out, bad
rng = random.Random(7); items = []
for k, (i, r) in enumerate(zip(ids, rows)):
    order = list(sys_h); rng.shuffle(order); hyps, bad = [], set()
    for s in order:
        m, b = marks(r["text"], sys_h[s][k]); hyps.append(dict(words=m)); bad |= b
    items.append(dict(id=i, text=r["text"], ref_words=[[w, j in bad] for j, w in enumerate(norm(r["text"]).split())], hyps=hyps, key=order))
assert len(items) == 82 and all(len(x["hyps"]) == 3 for x in items)
json.dump(items, open("ytnoisy/pass2_items.json", "w", encoding="utf8"), ensure_ascii=False)
print(len(items), "items; clips where all three agree with the transcript:", sum(not any(f for _, f in x["ref_words"]) for x in items))
