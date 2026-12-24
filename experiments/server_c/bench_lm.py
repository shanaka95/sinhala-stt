"""bench_lm.py MANIFEST OUT.json: the same Sinhala word model (lm4s.bin, alpha=beta=0.5, beam 48) on several CTC models, so the comparison with ours is like for like.
Scoring as bench.py (norm + jiwer). Each model's own vocabulary is mapped to pyctcdecode labels: pad/blank -> "", word delimiter -> " ", other special tokens -> unused private-use chars."""
import sys, json, re, os, numpy as np, torch, librosa
from jiwer import wer, cer
from norm import norm
from pyctcdecode import build_ctcdecoder
sys.path.insert(0, "."); from train import CHARS, znorm
rows = [json.loads(l) for l in open(sys.argv[1])]
GRID = [tuple(map(float, g.split(","))) for g in os.environ.get("GRID", "0.5,0.5").split()]   # "alpha,beta alpha,beta ..."; default = the shipped setting
MODELS = os.environ.get("MODELS", "own-t2+LM TriLinSL+LM janiduchamika+LM").split()
words = open("data2/lm/unigrams.txt", encoding="utf8").read().split()
def decoder(labels, al=0.5, be=0.5): return build_ctcdecoder(labels, "data2/lm/lm4s.bin", words, alpha=al, beta=be)
from transformers import AutoModelForCTC, AutoProcessor
out = json.load(open(sys.argv[2])) if os.path.exists(sys.argv[2]) else {}
save = lambda: json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False)
for name, mid in [(os.environ.get("OWN_NAME", "own-t2+LM"), os.environ.get("OWN", "runs/t2best")), ("TriLinSL+LM", "TriLinSL/w2v-bert-2.0-sinhala-30h"), ("janiduchamika+LM", "janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k")]:
    if name not in MODELS: continue
    m = AutoModelForCTC.from_pretrained(mid, dtype=torch.float16).cuda().eval()
    if os.path.exists(mid + "/chars.json"):   # one of our checkpoints
        labels = ["", "\ue000"] + CHARS[2:]     # id 0 <blank> -> blank, id 1 <pad> never emitted
        feats = lambda a: dict(input_values=torch.from_numpy(znorm(a).astype("f4"))[None, None])
    else:
        pr = AutoProcessor.from_pretrained(mid); tok = pr.tokenizer; inv = {i: t for t, i in tok.get_vocab().items()}
        n = m.config.vocab_size; blank = tok.pad_token_id; wd = getattr(tok, "word_delimiter_token", "|")
        labels = ["" if i == blank else " " if inv.get(i) == wd else chr(0xE001 + i) if (inv.get(i) is None or inv[i] in tok.all_special_tokens or len(inv[i]) != 1) else inv[i] for i in range(n)]
        feats = lambda a: dict(pr(a, sampling_rate=16000, return_tensors="pt"))
    assert labels.count("") == 1 and labels.count(" ") == 1, (name, labels[:8])
    LG = []
    with torch.inference_mode():
        for r in rows:
            a, _ = librosa.load(r["path"], sr=16000)
            LG.append(m(**{k: v.cuda().to(torch.float16) if v.is_floating_point() else v.cuda() for k, v in feats(a).items()}).logits[0].float().log_softmax(-1).cpu().numpy())
    for al, be in GRID:
        D = decoder(labels, al, be); hyps = [re.sub("[\ue000-\uf8ff]", "", D.decode(lg, beam_width=48)).strip() for lg in LG]
        R = [norm(r["text"]) for r in rows]; H = [norm(h) for h in hyps]; res = {}
        for s in dict.fromkeys(r["set"] for r in rows):
            ix = [i for i, r in enumerate(rows) if r["set"] == s]
            res[s] = dict(cer=round(100 * cer([R[i] for i in ix], [H[i] for i in ix]), 1), wer=round(100 * wer([R[i] for i in ix], [H[i] for i in ix]), 1))
        key = name if (al, be) == (0.5, 0.5) else f"{name}@a{al:g}b{be:g}"
        out[key] = dict(sets=res, hyps=hyps); print(key, res, flush=True)
    del m; torch.cuda.empty_cache(); save()   # keep finished models if a later one fails
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False)
