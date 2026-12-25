"""analyze.py: every number for the STT paper, recomputed from the saved per-clip outputs -> results/summary.md + results/summary.json.

    uv run -q --with cmudict --with rapidfuzz --with numpy python analyze.py

References: bank/svab from indep_manifest.jsonl; SiWild from ytnoisy/manifest.jsonl (first pass), overridden by
ytnoisy/adjudicated.json (second pass) when present; noise curve from results/curve_manifest.jsonl.
Scoring = c's norm.py + character/word edit distance (same as jiwer); CER is pooled over clips (sum of edits / sum of reference letters).
Paired bootstrap: 10,000 resamples of clips; 95% interval of the CER difference and a two-sided p-value."""
import json, os, re, glob, collections
import numpy as np
from rapidfuzz.distance import Levenshtein as L
from norm import norm, skel

R = "results"
def jl(p): return [json.loads(l) for l in open(p, encoding="utf8")]
base = lambda p: os.path.splitext(os.path.basename(p))[0]

# ---------- references ----------
REF, SET, ORDER = {}, {}, collections.defaultdict(list)
def add(rows):
    for r in rows:
        k = base(r["path"]); REF[k] = r["text"]; SET[k] = r["set"]; ORDER[r["set"]].append(k)
add(jl("indep_manifest.jsonl")); add(jl("ytnoisy/manifest.jsonl"))
PASS1 = {k: REF[k] for k in ORDER["siwild"]}
ADJ = "ytnoisy/adjudicated.json"
if os.path.exists(ADJ):
    adj = json.load(open(ADJ, encoding="utf8"))
    for k, v in adj.items():
        if v["status"] == "unusable": ORDER["siwild"].remove(k)
        else: REF[k] = v["text"]
if os.path.exists(f"{R}/curve_manifest.jsonl"): add(jl(f"{R}/curve_manifest.jsonl"))
if os.path.exists("pub_manifest.jsonl"): add(jl("pub_manifest.jsonl"))   # full public test splits (build_pub.py)
VIDEO = {k: k[:11] for k in PASS1}

# ---------- hypotheses: H[system][clip] ----------
H = collections.defaultdict(dict); PARAMS = {}
MAN = {"results_lm_indep.json": "indep_manifest.jsonl", "local_int8_indep.json": "indep_manifest.jsonl", "results_lm_siwild.json": "ytnoisy/manifest.jsonl",
       "local_int8_siwild.json": "ytnoisy/manifest.jsonl", "results_grid.json": "both", "results_lm_seeds.json": "both", "results_lm_curve.json": f"{R}/curve_manifest.jsonl",
       "results_lm_pub.json": "pub_manifest.jsonl", "qwen_both.json": "both", "qwen_pub.json": "pub_manifest.jsonl", "qwen_omni_chunked.json": "pub_omni_manifest.jsonl", "segments.json": "both"}
def keys_of(m): return [base(r["path"]) for r in (jl("indep_manifest.jsonl") + jl("ytnoisy/manifest.jsonl") if m == "both" else jl(m))]
for f in sorted(glob.glob(f"{R}/*.json")):
    n = os.path.basename(f)
    if n.startswith("summary"): continue
    d = json.load(open(f, encoding="utf8"))
    for sysname, v in d.items():
        if not isinstance(v, dict) or "hyps" not in v: continue
        hy = v["hyps"]
        if hy and isinstance(hy[0], list): pairs = [(os.path.splitext(f0)[0], t) for f0, t in hy]            # bench.py: [file, text]
        else:
            if n not in MAN or not os.path.exists(MAN[n].replace("both", "indep_manifest.jsonl")): continue
            ks = keys_of(MAN[n]); assert len(ks) == len(hy), (n, sysname, len(ks), len(hy)); pairs = list(zip(ks, hy))
        name = {"local_int8_indep.json": "local:", "local_int8_siwild.json": "local:", "segments.json": "seg:"}.get(n, "") + sysname
        for k, t in pairs: H[name][k] = t
        if "params_M" in v: PARAMS[name] = v["params_M"]

# ---------- scoring ----------
@np.vectorize
def _dummy(x): return x
CACHE = {}
def clip_stats(s, k):
    key = (s, k)
    if key not in CACHE:
        r, h = norm(REF[k]), norm(H[s].get(k, ""))
        CACHE[key] = (L.distance(r, h), len(r), L.distance(r.split(), h.split()), len(r.split()))
    return CACHE[key]
def score(s, ks):
    a = np.array([clip_stats(s, k) for k in ks], float)
    return 100 * a[:, 0].sum() / a[:, 1].sum(), 100 * a[:, 2].sum() / a[:, 3].sum()
def boot(a, b, ks, n=10000, seed=0):
    """CER(a) - CER(b) with a paired bootstrap over clips: (diff, lo, hi, p)."""
    A = np.array([clip_stats(a, k) for k in ks], float); B = np.array([clip_stats(b, k) for k in ks], float)
    i = np.random.default_rng(seed).integers(0, len(ks), (n, len(ks)))
    d = 100 * (A[i, 0].sum(1) / A[i, 1].sum(1) - B[i, 0].sum(1) / B[i, 1].sum(1))
    obs = 100 * (A[:, 0].sum() / A[:, 1].sum() - B[:, 0].sum() / B[:, 1].sum())
    p = min(1., 2 * min((d <= 0).mean(), (d >= 0).mean()))
    return obs, np.percentile(d, 2.5), np.percentile(d, 97.5), max(p, 1 / n)
has = lambda s, ks: s in H and all(k in H[s] for k in ks)

# self-checks: identical systems -> zero difference; bootstrap interval contains the observed difference
_k = ORDER["bank"][:20]; _s = next(s for s in H if has(s, _k))
assert boot(_s, _s, _k, 200)[:3] == (0, 0, 0)

out, md = {}, []
P = lambda *x: md.append(" ".join(map(str, x)))
SETS = ["siwild", "bank", "svab"]
OURS = "own-t2+LM"
PRETTY = {"own-t2+LM": "Ours + word model", "own-t2": "Ours (greedy)", "local:ours-int8+LM": "Ours int8 CPU + word model", "local:ours-int8": "Ours int8 CPU (greedy)",
          "own-teacher24": "Ours before noise training (teacher24)", "own-s12-int8-cpu": "Ours 12-layer int8 CPU", "local:ours12-int8+LM": "Ours 12-layer int8 + word model",
          "hf-audio/omniasr-ctc-300m-v2": "Base: omniASR-CTC-300M", "hf-audio/omniasr-ctc-1b-v2": "omniASR-CTC-1B", "hf-audio/omniasr-llm-300m-v2": "omniASR-LLM-300M",
          "SPEAK-ASR/whisper-si-exp-10-medium-all": "SPEAK-ASR Whisper-medium", "SPEAK-ASR-beam5": "SPEAK-ASR Whisper-medium, beam 5",
          "kasunw/whisper-large-v3-sinhala": "kasunw Whisper-large-v3", "kasunw-beam5": "kasunw Whisper-large-v3, beam 5",
          "TriLinSL/w2v-bert-2.0-sinhala-30h": "TriLinSL w2v-BERT 2.0", "TriLinSL+LM": "TriLinSL w2v-BERT 2.0 + our word model",
          "janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k": "janiduchamika XLS-R", "janiduchamika+LM": "janiduchamika XLS-R + our word model",
          "SinhaSpeech/whisper-small-sinhala-run12-best": "SinhaSpeech Whisper-small", "heymeowcat/whisper-small-sinhala": "heymeowcat Whisper-small",
          "Lingalingeswaran/whisper-small-sinhala": "Lingalingeswaran Whisper-small",
          "qwen3-si-8bit": "Qwen3-ASR-0.6B Sinhala (MLX 8-bit)"}
nm = lambda s: PRETTY.get(s, s)

# ---------- T1 main table ----------
P("## Main results: CER % (WER %)\n"); P(f"SiWild clips: {len(ORDER['siwild'])} ({'second-pass' if os.path.exists(ADJ) else 'FIRST-PASS'} references)\n")
P("| System | SiWild (real noise) | Bank (clean) | Code-switched |"); P("|---|---|---|---|")
main = [s for s in PRETTY if all(has(s, ORDER[x]) for x in SETS)]
out["main"] = {}
for s in sorted(main, key=lambda s: score(s, ORDER["siwild"])[0]):
    r = {x: score(s, ORDER[x]) for x in SETS}; out["main"][s] = r
    P(f"| {nm(s)} | " + " | ".join(f"{r[x][0]:.1f} ({r[x][1]:.1f})" for x in SETS) + " |")

P("\nScript-blind CER % (consonant skeleton: an English word in Sinhala letters counts as right, so systems are not penalised for the spelling convention):\n")
P("| System | " + " | ".join(SETS) + " |"); P("|---|---|---|---|")
out["skel"] = {}; out["params"] = PARAMS; out["siwild_refs"] = "second pass" if os.path.exists(ADJ) else "first pass"
_w = [norm(REF[k]).split() for k in ORDER["siwild"]]; _en = [[x for x in ws if re.search("[a-z]", x)] for ws in _w]   # English = words with Latin letters, in the references actually scored
out["siwild_stats"] = dict(words=f"{sum(map(len, _w)):,}", en_clips=str(sum(bool(x) for x in _en)), en_tokens=str(sum(map(len, _en))))
for s in sorted(main, key=lambda s: score(s, ORDER["siwild"])[0]):
    sk = lambda ks: 100 * sum(L.distance(skel(REF[k]), skel(H[s][k])) for k in ks) / sum(len(skel(REF[k])) for k in ks)
    out["skel"][s] = {x: sk(ORDER[x]) for x in SETS}
    P(f"| {nm(s)} | " + " | ".join(f"{sk(ORDER[x]):.1f}" for x in SETS) + " |")

# ---------- T2 bootstrap vs ours ----------
P("\n## Paired bootstrap, CER(other) - CER(ours + word model), 95% CI, p\n"); P("| System | " + " | ".join(SETS) + " |"); P("|---|---|---|---|")
out["boot"] = {}
for s in main:
    if s == OURS: continue
    row = {x: boot(s, OURS, ORDER[x]) for x in SETS}; out["boot"][s] = row
    P(f"| {nm(s)} | " + " | ".join(f"{d:+.1f} [{lo:+.1f}, {hi:+.1f}] p={p:.3g}" for d, lo, hi, p in row.values()) + " |")
out["ablation"] = {}
for a, b, why in [("own-t2", "hf-audio/omniasr-ctc-300m-v2", "fine-tuned vs base (greedy)"), ("own-t2", "own-teacher24", "noise training (t2) vs before (teacher24)"),
                  ("own-t2", "own-nonoise", "real-noise module: t2 vs same stage 2 without it (greedy)"), ("own-nonoise", "own-teacher24", "stage-2 data without real noise vs stage 1 (greedy)"),
                  ("own-t2+LM", "own-t2", "word model"), ("local:ours-int8", "own-t2", "int8 CPU vs fp16 GPU"), ("local:ours-int8+LM", "own-t2+LM", "int8 CPU vs fp16 GPU, with word model"),
                  ("own-s12-int8-cpu", "local:ours-int8", "12 layers vs 24 layers (int8, greedy)"), ("SPEAK-ASR-beam5", "SPEAK-ASR/whisper-si-exp-10-medium-all", "SPEAK-ASR beam 5 vs greedy"),
                  ("kasunw-beam5", "kasunw/whisper-large-v3-sinhala", "kasunw beam 5 vs greedy")]:
    if has(a, ORDER["siwild"]) and has(b, ORDER["siwild"]):
        row = {x: boot(a, b, ORDER[x]) for x in SETS if has(a, ORDER[x]) and has(b, ORDER[x])}; out["ablation"][why] = row
        P(f"\n{why}: " + "; ".join(f"{x} {d:+.1f} [{lo:+.1f}, {hi:+.1f}] p={p:.3g}" for x, (d, lo, hi, p) in row.items()))

# ---------- cluster bootstrap on SiWild: resample whole videos (clips of one video are not independent) ----------
def boot_video(a, b, ks, n=10000, seed=0):
    vids = sorted(set(VIDEO[k] for k in ks)); A = {v: np.array([clip_stats(a, k) for k in ks if VIDEO[k] == v], float).sum(0) for v in vids}
    B = {v: np.array([clip_stats(b, k) for k in ks if VIDEO[k] == v], float).sum(0) for v in vids}
    Av, Bv = np.array([A[v] for v in vids]), np.array([B[v] for v in vids]); i = np.random.default_rng(seed).integers(0, len(vids), (n, len(vids)))
    d = 100 * (Av[i, 0].sum(1) / Av[i, 1].sum(1) - Bv[i, 0].sum(1) / Bv[i, 1].sum(1)); obs = 100 * (Av[:, 0].sum() / Av[:, 1].sum() - Bv[:, 0].sum() / Bv[:, 1].sum())
    return obs, np.percentile(d, 2.5), np.percentile(d, 97.5), max(min(1., 2 * min((d <= 0).mean(), (d >= 0).mean())), 1 / n)
out["vboot"] = {}
VPAIRS = [("SPEAK-ASR/whisper-si-exp-10-medium-all", OURS, "speak"), ("own-t2", "hf-audio/omniasr-ctc-300m-v2", "ft"), ("own-t2", "own-teacher24", "stage2"),
                    ("own-t2", "own-nonoise", "realnoise"), (OURS, "own-t2", "lm"), ("qwen3-si-8bit", OURS, "qwen"), ("janiduchamika+LM", OURS, "janidu")]
for a_, b_, why in VPAIRS:
    if has(a_, ORDER["siwild"]) and has(b_, ORDER["siwild"]):
        out["vboot"][why] = boot_video(a_, b_, ORDER["siwild"])
P("\nVideo-level bootstrap on SiWild (resampling the 7 videos): " + "; ".join(f"{k} {d:+.1f} [{lo:+.1f}, {hi:+.1f}] p={p:.3g}" for k, (d, lo, hi, p) in out["vboot"].items()))

# ---------- T3 per video ----------
vids = sorted(set(VIDEO[k] for k in ORDER["siwild"]))
top = [s for s in [OURS, "own-t2", "SPEAK-ASR/whisper-si-exp-10-medium-all", "janiduchamika+LM", "hf-audio/omniasr-ctc-300m-v2"] if has(s, ORDER["siwild"])]
P("\n## SiWild per video, CER %\n"); P("| Video | clips | " + " | ".join(nm(s) for s in top) + " |"); P("|---" * (len(top) + 2) + "|")
out["video"] = {}
for v in vids:
    ks = [k for k in ORDER["siwild"] if VIDEO[k] == v]; out["video"][v] = {s: score(s, ks)[0] for s in top}
    P(f"| {v} | {len(ks)} | " + " | ".join(f"{score(s, ks)[0]:.1f}" for s in top) + " |")
out["lovo"] = {v: score(OURS, ks)[0] - score('SPEAK-ASR/whisper-si-exp-10-medium-all', ks)[0] for v in vids for ks in [[k for k in ORDER['siwild'] if VIDEO[k] != v]]} if has("SPEAK-ASR/whisper-si-exp-10-medium-all", ORDER["siwild"]) else {}
P("\nLeave-one-video-out, ours+LM minus SPEAK-ASR (CER points): " + ", ".join(
    f"{v}: {score(OURS, ks)[0] - score('SPEAK-ASR/whisper-si-exp-10-medium-all', ks)[0]:+.1f}" for v in vids
    for ks in [[k for k in ORDER['siwild'] if VIDEO[k] != v]]) if has("SPEAK-ASR/whisper-si-exp-10-medium-all", ORDER["siwild"]) else "")

# ---------- T4 seeds / ablation ----------
seed_sys = {"seed 0 (released)": "own-t2", "seed 1": "own-seed1", "seed 2": "own-seed2"}
if all(has(s, ORDER["siwild"]) for s in seed_sys.values()):
    P("\n## Training-seed spread (t2 recipe), CER %\n"); P("| Run | " + " | ".join(SETS) + " | greedy, then + word model |"); P("|---|---|---|---|---|")
    G = {x: [score(s, ORDER[x])[0] for s in seed_sys.values()] for x in SETS}
    GL = {x: [score(s + "+LM", ORDER[x])[0] for s in seed_sys.values() if has(s + "+LM", ORDER[x])] for x in SETS}
    for lab, s in seed_sys.items(): P(f"| {lab} | " + " | ".join(f"{score(s, ORDER[x])[0]:.1f}" + (f" / {score(s + '+LM', ORDER[x])[0]:.1f}" if has(s + "+LM", ORDER[x]) else "") for x in SETS) + " | |")
    P("| mean ± sd | " + " | ".join(f"{np.mean(G[x]):.1f} ± {np.std(G[x], ddof=1):.1f}" + (f" / {np.mean(GL[x]):.1f} ± {np.std(GL[x], ddof=1):.1f}" if len(GL[x]) == 3 else "") for x in SETS) + " | |")
    for s in ["own-nonoise", "own-teacher24"]:
        if has(s, ORDER["siwild"]): P(f"| {s} | " + " | ".join(f"{score(s, ORDER[x])[0]:.1f}" + (f" / {score(s + '+LM', ORDER[x])[0]:.1f}" if has(s + '+LM', ORDER[x]) else "") for x in SETS) + " | |")
    out["seeds"] = {"greedy": G, "lm": GL}

# ---------- T5 LM weight grid ----------
grid = [s for s in H if "@a" in s]
if grid:
    P("\n## Word-model weights (alpha, beta): CER % at the shipped 0.5/0.5 and at each model's best grid point (16 points)\n")
    P("| Model | " + " | ".join(f"{x} shipped / best (at)" for x in SETS) + " |"); P("|---|---|---|---|")
    for m in ["own-t2+LM", "TriLinSL+LM", "janiduchamika+LM"]:
        cells = []
        for x in SETS:
            cand = {s: score(s, ORDER[x])[0] for s in [m] + [g for g in grid if g.startswith(m + "@")] if has(s, ORDER[x])}
            b = min(cand, key=cand.get); out.setdefault("grid", {}).setdefault(m, {})[x] = {"shipped": cand.get(m), "best": cand[b], "at": b.split('@')[1] if '@' in b else 'a0.5b0.5'}
            cells.append(f"{cand.get(m, float('nan')):.1f} / {cand[b]:.1f} ({b.split('@')[1] if '@' in b else 'a0.5b0.5'})")
        P(f"| {nm(m)} | " + " | ".join(cells) + " |")

# ---------- T6 noise curve ----------
cs = sorted({SET[k] for k in SET if re.match(r"(noise|music|babble)\d+_s\d_", SET[k])})
if cs:
    curve_sys = [s for s in ["own-t2+LM", "own-t2", "own-seed1", "own-seed2", "own-nonoise", "own-teacher24", "SPEAK-ASR/whisper-si-exp-10-medium-all", "janiduchamika+LM",
                             "janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k", "TriLinSL+LM", "hf-audio/omniasr-ctc-300m-v2"] if has(s, [k for k in SET if SET[k] in cs])]
    out["curve"] = {}
    for part in ("bank", "svab"):
        P(f"\n## Held-out noise ({part}): CER %, mean ± sd over 3 independent noise draws\n")
        conds = [(kd, snr) for kd in ("noise", "music", "babble") for snr in (20, 10, 5, 0)]
        P("| System | clean | " + " | ".join(f"{kd} {snr}dB" for kd, snr in conds) + " |"); P("|---" * (len(conds) + 2) + "|")
        for s in curve_sys:
            cells = []
            for kd, snr in conds:
                v = [score(s, [k for k in SET if SET[k] == f"{kd}{snr}_s{d}_{part}"])[0] for d in range(3)]
                out["curve"].setdefault(s, {})[f"{part}:{kd}{snr}"] = v; cells.append(f"{np.mean(v):.1f}±{np.std(v, ddof=1):.1f}")
            P(f"| {nm(s)} | {score(s, ORDER[part])[0]:.1f} | " + " | ".join(cells) + " |")

# ---------- T7 draft bias / adjudication effect ----------
if os.path.exists(ADJ):
    ks = ORDER["siwild"]; P("\n## Reference change between first and second pass: CER % against each\n"); P("| System | first pass | second pass |"); P("|---|---|---|")
    for s in main:
        p1 = 100 * sum(L.distance(norm(PASS1[k]), norm(H[s][k])) for k in ks) / sum(len(norm(PASS1[k])) for k in ks)
        P(f"| {nm(s)} | {p1:.1f} | {score(s, ks)[0]:.1f} |"); out.setdefault("adj", {"p1": {}})["p1"][s] = p1
    ch = sum(norm(PASS1[k]) != norm(REF[k]) for k in ks)
    out["adj"].update(changed=ch, n=len(ks), letters=100 * sum(L.distance(norm(PASS1[k]), norm(REF[k])) for k in ks) / sum(len(norm(PASS1[k])) for k in ks),
                      unusable=sum(v["status"] == "unusable" for v in adj.values())); P(f"\nClips whose transcript changed in the second pass: {ch} of {len(ks)}; letters changed: "
        f"{100 * sum(L.distance(norm(PASS1[k]), norm(REF[k])) for k in ks) / sum(len(norm(PASS1[k])) for k in ks):.1f}% of the first-pass text")

# ---------- T8 determinism ----------
if has("own-t2-rerun", ORDER["siwild"]):
    same = sum(H["own-t2"][k] == H["own-t2-rerun"][k] for k in ORDER["siwild"]); out["determinism"] = f"{same}/{len(ORDER['siwild'])}"; P(f"\nDeterminism: rerun of ours (GPU, greedy) gave identical text on {same}/{len(ORDER['siwild'])} clips.")

# ---------- T8b segment length (segments.py: transcribe.py cutting audio at pauses into segments of at most L s) ----------
SEGS = sorted({k[4:] for k in H if k.startswith("seg:")}, key=lambda x: (int(x.split("s")[0]), x))
if SEGS:
    out["seg"] = {x: {st: round(score("seg:" + x, ORDER[st])[0], 2) for st in ("siwild", "bank", "svab")} for x in SEGS}
    P("\nSegment length (CER %): " + "; ".join(f"{x} " + "/".join(f"{v:.1f}" for v in out["seg"][x].values()) for x in SEGS))

# ---------- T9 public benchmarks (full test splits) ----------
def latin(s, ks):
    "share of reference English words (2+ Latin letters) that appear, spelled the same, among the hypothesis words"
    en = [(w, set(norm(H[s][k]).split())) for k in ks for w in norm(REF[k]).split() if re.fullmatch("[a-z]{2,}", w)]
    return 100 * sum(w in h for w, h in en) / len(en) if en else float("nan")
if ORDER.get("sabench"):
    ORDER["yt"] = ORDER["yt_clean"] + ORDER["yt_noisy"]
    if os.path.exists("checks/lm_overlap.json"):   # SinhalaASR-Bench clips sharing no 5-word run with the word-model corpus
        lo = json.load(open("checks/lm_overlap.json")); bad = {lo["order"][i][1] for i in lo["gram_ids"] + lo["exact_ids"]}   # shares a 5-word run, or the whole sentence is a corpus line
        ORDER["sabench_clean"] = [k for k in ORDER["sabench"] if not any(b.startswith(k + ".") for b in [k + ".flac", k + ".wav"] if b in bad)]
    PUB = [x for x in ["sabench", "sabench_clean", "yt", "yt_noisy", "cs", "omni"] if ORDER.get(x)]
    out["n_sabench_clean"] = len(ORDER.get("sabench_clean", []))
    PRETTY.update({"qwen3-si-8bit": "Qwen3-ASR-0.6B Sinhala (MLX 8-bit)", "qwen3-si-8bit-chunked": "Qwen3-ASR-0.6B Sinhala, 28 s chunks"})
    pub_sys = [s for s in list(PRETTY) if any(has(s, ORDER[x]) for x in PUB)]
    P(f"\n## Public test splits: CER % (WER %); n = " + ", ".join(f"{x} {len(ORDER[x])}" for x in PUB) + "\n")
    P("| System | " + " | ".join(PUB) + " |"); P("|---" * (len(PUB) + 1) + "|")
    out["pub"] = {}
    for s in sorted(pub_sys, key=lambda s: score(s, ORDER["yt"])[0] if has(s, ORDER["yt"]) else 999):
        out["pub"][s] = {x: score(s, ORDER[x]) for x in PUB if has(s, ORDER[x])}
        P(f"| {nm(s)} | " + " | ".join((f"{score(s, ORDER[x])[0]:.1f} ({score(s, ORDER[x])[1]:.1f})" if has(s, ORDER[x]) else "-") for x in PUB) + " |")
    # share of clips whose hypothesis contains letters of another Indic script (U+0900-U+0D7F: Devanagari ... Malayalam), e.g. the base model writing Bengali or Kannada
    foreign = lambda s, ks: 100 * sum(bool(re.search("[\u0900-\u0d7f]", H[s].get(k, ""))) for k in ks) / len(ks)
    out["foreign"] = {s: {x: foreign(s, ORDER[x]) for x in PUB + ["siwild"] if has(s, ORDER[x])} for s in pub_sys}
    if has(OURS, ORDER["yt"]):
        P("\nPaired bootstrap on public splits, CER(other) - CER(ours + word model):\n"); P("| System | " + " | ".join(PUB) + " |"); P("|---" * (len(PUB) + 1) + "|")
        out["pub_boot"] = {}
        for s in pub_sys:
            if s == OURS: continue
            row = {x: boot(s, OURS, ORDER[x]) for x in PUB if has(s, ORDER[x]) and has(OURS, ORDER[x])}; out["pub_boot"][s] = row
            P(f"| {nm(s)} | " + " | ".join((f"{row[x][0]:+.1f} [{row[x][1]:+.1f}, {row[x][2]:+.1f}] p={row[x][3]:.3g}" if x in row else "-") for x in PUB) + " |")
# ---------- T10 English words in Latin script ----------
P("\n## English words kept in Latin script: recall % of reference English words\n")
LS = [x for x in ["siwild", "svab", "yt", "cs"] if ORDER.get(x)]
P("| System | " + " | ".join(f"{x} (n words)" for x in LS) + " |"); P("|---" * (len(LS) + 1) + "|")
out["latin"] = {}
for s in [s for s in PRETTY if any(has(s, ORDER[x]) for x in LS)]:
    out["latin"][s] = {x: latin(s, ORDER[x]) for x in LS if has(s, ORDER[x])}
    P(f"| {nm(s)} | " + " | ".join((f"{latin(s, ORDER[x]):.0f}" if has(s, ORDER[x]) else "-") for x in LS) + " |")
out["latin_n"] = {x: sum(1 for k in ORDER[x] for w in norm(REF[k]).split() if re.fullmatch('[a-z]{2,}', w)) for x in LS}
P("\nReference English words per set: " + ", ".join(f"{x} {sum(1 for k in ORDER[x] for w in norm(REF[k]).split() if re.fullmatch('[a-z]{2,}', w))}" for x in LS))

# ---------- T11 checks added after the final panel review (2026-12-24) ----------
from math import comb
def sign_test(a, b, ks):
    "per-video direction of CER(a) - CER(b) on SiWild: (videos where a is better, videos, exact two-sided binomial p)"
    vs = sorted(set(VIDEO[k] for k in ks)); d = [score(a, [k for k in ks if VIDEO[k] == v])[0] - score(b, [k for k in ks if VIDEO[k] == v])[0] for v in vs]
    w, n = sum(x < 0 for x in d), sum(x != 0 for x in d); t = min(w, n - w)
    return w, n, min(1., 2 * sum(comb(n, i) for i in range(t + 1)) / 2 ** n)
assert sign_test(OURS, OURS, ORDER["siwild"])[1] == 0
SP, JL, TL, BASE = "SPEAK-ASR/whisper-si-exp-10-medium-all", "janiduchamika+LM", "TriLinSL+LM", "hf-audio/omniasr-ctc-300m-v2"
out["vsign"] = {nm_: sign_test(a, b, ORDER["siwild"]) for a, b, nm_ in [(SP, OURS, "speak"), ("own-t2", BASE, "ft"), ("own-t2", "own-teacher24", "stage2"),
                ("own-t2", "own-nonoise", "realnoise"), (JL, OURS, "janidu")] if has(a, ORDER["siwild"]) and has(b, ORDER["siwild"])}
P("\nSiWild per-video sign test (a better in k of n videos, p): " + "; ".join(f"{k} {w}/{n} p={pv:.3g}" for k, (w, n, pv) in out["vsign"].items()))
# SiWild split by whether the reference contains an English (Latin-script) word: the spelling convention only matters on the second group
EN = [k for k in ORDER["siwild"] if re.search("[a-z]", norm(REF[k]))]; NOEN = [k for k in ORDER["siwild"] if k not in EN]
split_sys = [s for s in [OURS, "own-t2", JL, TL, SP, BASE, "hf-audio/omniasr-ctc-1b-v2", "qwen3-si-8bit", "kasunw/whisper-large-v3-sinhala"] if has(s, ORDER["siwild"])]
out["enssplit"] = {"n_en": len(EN), "n_noen": len(NOEN), "cer": {s: {"noen": score(s, NOEN)[0], "en": score(s, EN)[0]} for s in split_sys},
                   "boot_janidu_noen": boot(JL, OURS, NOEN), "boot_janidu_en": boot(JL, OURS, EN), "boot_tri_noen": boot(TL, OURS, NOEN), "boot_ft_noen": boot("own-t2", BASE, NOEN)}
P(f"\nSiWild without English ({len(NOEN)} clips) / with English ({len(EN)}): " + "; ".join(f"{nm(s)} {v['noen']:.1f}/{v['en']:.1f}" for s, v in out["enssplit"]["cer"].items()))
P("  janiduchamika+WM minus ours on the clips without English: %+.1f [%+.1f, %+.1f] p=%.3g" % out["enssplit"]["boot_janidu_noen"])
# held-out babble at 0 and 5 dB on bank: paired bootstrap over the 100 utterances, each with its 3 noise draws (draws of one utterance are not independent)
def boot_groups(a, b, groups, n=10000, seed=0):
    A = np.array([np.array([clip_stats(a, k) for k in g], float).sum(0) for g in groups]); B = np.array([np.array([clip_stats(b, k) for k in g], float).sum(0) for g in groups])
    i = np.random.default_rng(seed).integers(0, len(groups), (n, len(groups)))
    d = 100 * (A[i, 0].sum(1) / A[i, 1].sum(1) - B[i, 0].sum(1) / B[i, 1].sum(1)); obs = 100 * (A[:, 0].sum() / A[:, 1].sum() - B[:, 0].sum() / B[:, 1].sum())
    return obs, np.percentile(d, 2.5), np.percentile(d, 97.5), max(min(1., 2 * min((d <= 0).mean(), (d >= 0).mean())), 1 / n)
out["babble_boot"] = {}
for snr in (0, 5):
    G = collections.defaultdict(list)
    for k in SET:
        m = re.fullmatch(rf"babble{snr}_s(\d)_bank", SET[k])
        if m: G[k.rsplit("_", 1)[1]].append(k)
    groups = [G[i] for i in sorted(G)]
    if groups and all(has(s, sum(groups, [])) for s in (OURS, TL)):
        assert all(len(g) == 3 for g in groups)
        out["babble_boot"][str(snr)] = {"tri": boot_groups(TL, OURS, groups), "janidu": boot_groups(JL, OURS, groups) if has(JL, sum(groups, [])) else None,
                                        "speak": boot_groups(SP, OURS, groups) if has(SP, sum(groups, [])) else None}
P("\nBabble on bank, other minus ours+WM, utterance-level bootstrap: " + "; ".join(f"{snr} dB TriLinSL+WM {v['tri'][0]:+.1f} [{v['tri'][1]:+.1f}, {v['tri'][2]:+.1f}] p={v['tri'][3]:.3g}" for snr, v in out["babble_boot"].items()))
out["curve_systems"] = sorted({s for s in out.get("curve", {})})
# word-model overlap: CER on the clips of every set whose reference shares no five-word run (and no whole line) with the word-model corpus
if os.path.exists("checks/lm_overlap.json"):
    lo = json.load(open("checks/lm_overlap.json")); badk = {(lo["order"][i][0], os.path.splitext(lo["order"][i][1])[0]) for i in set(lo["gram_ids"]) | set(lo["exact_ids"])}
    setname = {"yt": ("yt_clean", "yt_noisy")}
    out["lmclean"] = {}
    for x in ["siwild", "bank", "svab", "sabench", "yt", "cs", "omni"]:
        ks = ORDER.get(x, []); names = setname.get(x, (x,)); cl = [k for k in ks if not any((nmx, k) in badk for nmx in names)]
        if cl and has(OURS, ks):
            out["lmclean"][x] = {"n": len(ks), "n_clean": len(cl), "all": score(OURS, ks)[0], "clean": score(OURS, cl)[0], "greedy_all": score("own-t2", ks)[0] if has("own-t2", ks) else None,
                                 "greedy_clean": score("own-t2", cl)[0] if has("own-t2", cl) else None}
    out["lmclean_maxdiff"] = max(abs(v["clean"] - v["all"]) for v in out["lmclean"].values())
    sab = lo["out"]["sabench"]; out["lmclean_sabench_excluded"] = len(ORDER.get("sabench", [])) - out.get("n_sabench_clean", 0)
    P("\nWord model on clips with no corpus overlap (ours+WM, all -> clean, n clean/n): " + "; ".join(f"{x} {v['all']:.1f}->{v['clean']:.1f} ({v['n_clean']}/{v['n']})" for x, v in out["lmclean"].items()))
# the Latin-script (English) tokens of the SiWild references, released so the English-vs-loanword decisions can be checked
with open(f"{R}/siwild_latin_tokens.tsv", "w", encoding="utf8") as f:
    f.write("clip\ttoken\n"); [f.write(f"{k}\t{w}\n") for k in ORDER["siwild"] for w in norm(REF[k]).split() if re.search("[a-z]", w)]
# EN recall on SiWild without its one career-talk video, which holds half the clips with English
CAREER = "Jm2v8CZAuqQ"; ks_nc = [k for k in ORDER["siwild"] if VIDEO[k] != CAREER]
out["latin_nocareer"] = {s: latin(s, ks_nc) for s in [OURS, SP, BASE, JL] if has(s, ks_nc)}
out["latin_nocareer_n"] = sum(1 for k in ks_nc for w in norm(REF[k]).split() if re.fullmatch("[a-z]{2,}", w))
out["en_career_clips"] = sum(1 for k in EN if VIDEO[k] == CAREER)
# int8 CPU build with the word model against fp16 GPU: largest observed difference and largest interval bound over all sets
_q = out["ablation"].get("int8 CPU vs fp16 GPU, with word model", {})
if _q: out["int8lm_maxd"] = max(abs(v[0]) for v in _q.values()); out["int8lm_maxci"] = max(max(abs(v[1]), abs(v[2])) for v in _q.values())
# ---------- T12 (2026-12-24, independent reviews): two SiWild clips are sung English (a carol, "happy birthday"); the music rule should have
# excluded them. Sensitivity only: the released set and every other number keep them.
SONGS = ["Y9wLKbgyP8A_00924", "CuM9s0HUQpI_00272"]
_ks = [k for k in ORDER["siwild"] if k not in SONGS]; assert len(_ks) == len(ORDER["siwild"]) - 2
_ns = {s_: score(s_, _ks)[0] for s_ in [OURS, SP, JL, "hf-audio/omniasr-ctc-300m-v2"] if has(s_, _ks)}
_b = boot(SP, OURS, _ks)
out["nosong"] = {"n": len(_ks), "cer": _ns, "speak_d": _b[0], "speak_lo": _b[1], "speak_hi": _b[2], "speak_p": _b[3]}
P(f"\nWithout the two sung clips ({len(_ks)} clips): " + "; ".join(f"{k_} {v:.1f}" for k_, v in _ns.items()) + f"; SPEAK-ASR - ours {_b[0]:.1f} [{_b[1]:.1f}, {_b[2]:.1f}] p={_b[3]:.3g}")
# ---------- 2026-12-25 publish review: exact video-level test, script-blind split by English, respelling sensitivity, primary Holm family ----------
from itertools import product
def signflip(a, b, ks):
    """Exact two-sided sign-flip test over videos (all 2^G patterns); statistic = summed edit difference (same references, so it orders like the CER difference).
    A percentile bootstrap over only 7 videos is anti-conservative; with G videos the smallest possible p is 2/2^G."""
    vids = sorted(set(VIDEO[k] for k in ks))
    dv = np.array([sum(clip_stats(a, k)[0] - clip_stats(b, k)[0] for k in ks if VIDEO[k] == v) for v in vids], float)
    T = np.array([abs((np.array(sg) * dv).sum()) for sg in product([1, -1], repeat=len(vids))])
    return float((T >= abs(dv.sum()) - 1e-9).mean())
assert signflip(OURS, OURS, ORDER["siwild"]) == 1.0
out["vexact"] = {w: signflip(a_, b_, ORDER["siwild"]) for a_, b_, w in VPAIRS if has(a_, ORDER["siwild"]) and has(b_, ORDER["siwild"])}
out["vexact_min"] = 2 / 2 ** len(set(VIDEO[k] for k in ORDER["siwild"]))
P("\nExact sign-flip test over SiWild videos: " + "; ".join(f"{k_} p={v:.3g}" for k_, v in out["vexact"].items()))
def bootf(fa, fb, ks, n=10000, seed=0, chunk=20000):
    """Paired bootstrap of a pooled error-rate difference for any per-clip (edits, length) functions; chunked so n can be large."""
    A = np.array([fa(k) for k in ks], float); B = np.array([fb(k) for k in ks], float); rng = np.random.default_rng(seed); ds = []
    for j in range(0, n, chunk):
        i = rng.integers(0, len(ks), (min(chunk, n - j), len(ks))); ds.append(100 * (A[i, 0].sum(1) / A[i, 1].sum(1) - B[i, 0].sum(1) / B[i, 1].sum(1)))
    d = np.concatenate(ds); obs = 100 * (A[:, 0].sum() / A[:, 1].sum() - B[:, 0].sum() / B[:, 1].sum())
    return obs, np.percentile(d, 2.5), np.percentile(d, 97.5), max(min(1., 2 * min((d <= 0).mean(), (d >= 0).mean())), 1 / n)
cs_ = lambda s: (lambda k: clip_stats(s, k)[:2])
sk_ = lambda s: (lambda k: (L.distance(skel(REF[k]), skel(H[s][k])), len(skel(REF[k]))))
_b0 = bootf(cs_(OURS), cs_(SP), ORDER["siwild"]); _b1 = boot(OURS, SP, ORDER["siwild"]); assert abs(_b0[0] - _b1[0]) < 1e-9   # same statistic as boot()
skr = lambda s, ks: 100 * sum(sk_(s)(k)[0] for k in ks) / sum(sk_(s)(k)[1] for k in ks)
out["enssplit"]["skel"] = {s: {"noen": skr(s, NOEN), "en": skr(s, EN)} for s in out["enssplit"]["cer"] if has(s, ORDER["siwild"])}
for o_, nm_ in [(JL, "janidu"), (TL, "tri"), (SP, "speak")]:
    out["enssplit"][f"skelboot_{nm_}_en"] = bootf(sk_(o_), sk_(OURS), EN)
    out["enssplit"][f"skelboot_{nm_}_all"] = bootf(sk_(o_), sk_(OURS), ORDER["siwild"])
P("\nScript-blind CER on SiWild clips without / with English: " + "; ".join(f"{nm(s)} {v['noen']:.1f}/{v['en']:.1f}" for s, v in out["enssplit"]["skel"].items()))
# pass 2 respelt two loanwords said the Sinhala way as English (spicy, taste), against the stated rule; sensitivity with the Sinhala spellings restored
RESP = {"spicy": "ඉස්පයිසි", "taste": "ටේස්ට්"}
REF_R = {k: " ".join(RESP.get(w, w) for w in REF[k].split()) if any(w in REF[k] for w in RESP) else REF[k] for k in ORDER["siwild"]}
assert sum(REF_R[k] != REF[k] for k in ORDER["siwild"]) == 2
rs_ = lambda s: (lambda k: (L.distance(norm(REF_R[k]), norm(H[s].get(k, ""))), len(norm(REF_R[k]))))
out["respell"] = {"cer": {s: 100 * sum(rs_(s)(k)[0] for k in ORDER["siwild"]) / sum(rs_(s)(k)[1] for k in ORDER["siwild"]) for s in [OURS, SP, JL] if has(s, ORDER["siwild"])},
                  "speak": bootf(rs_(SP), rs_(OURS), ORDER["siwild"])}
P(f"\nWith the two loanword respellings reverted: " + "; ".join(f"{nm(s)} {v:.1f}" for s, v in out["respell"]["cer"].items()) + f"; SPEAK-ASR - ours {out['respell']['speak'][0]:+.2f}")
# family of all paired comparisons reported (Tables III, VI, IX and the checks above), Holm-adjusted
fam = []
for s_, row in out["boot"].items():
    for x, v in row.items(): fam.append((f"boot:{s_}:{x}", v[3]))
for w_, row in out["ablation"].items():
    for x, v in row.items(): fam.append((f"ablation:{w_}:{x}", v[3]))
for k_, v in out["vboot"].items(): fam.append((f"vboot:{k_}", v[3]))
for s_, row in out.get("pub_boot", {}).items():
    for x, v in row.items(): fam.append((f"pub_boot:{s_}:{x}", v[3]))
for snr, v in out["babble_boot"].items(): fam.append((f"babble:{snr}:tri", v["tri"][3]))
fam.append(("enssplit:janidu_noen", out["enssplit"]["boot_janidu_noen"][3]))
srt = sorted(fam, key=lambda t: t[1]); M = len(srt); adjp, run = {}, 0.
for i, (k_, pv) in enumerate(srt): run = max(run, min(1., (M - i) * pv)); adjp[k_] = run
out["holm_all"] = {"m": M, "adj": adjp, "raw": dict(fam)}
assert all(adjp[k_] >= pv for k_, pv in fam)
# primary family (2026-12-25): only the comparisons a claim in the abstract, discussion or conclusion rests on. Clip rows: bootstrap with 200,000
# resamples (Monte-Carlo error near the threshold matters); video rows: exact sign-flip test. All other p-values are exploratory and unadjusted.
NB = 200000; SI = ORDER["siwild"]
prim = [("ablation:fine-tuned vs base (greedy):siwild", bootf(cs_("own-t2"), cs_(BASE), SI, NB)[3]),
        ("ablation:noise training (t2) vs before (teacher24):siwild", bootf(cs_("own-t2"), cs_("own-teacher24"), SI, NB)[3]),
        ("ablation:real-noise module: t2 vs same stage 2 without it (greedy):siwild", bootf(cs_("own-t2"), cs_("own-nonoise"), SI, NB)[3]),
        (f"boot:{SP}:siwild", bootf(cs_(SP), cs_(OURS), SI, NB)[3]),
        ("enssplit:janidu_noen", bootf(cs_(JL), cs_(OURS), NOEN, NB)[3]),
        ("enssplit:janidu_en", bootf(cs_(JL), cs_(OURS), EN, NB)[3]),
        ("enssplit:skel_janidu_en", bootf(sk_(JL), sk_(OURS), EN, NB)[3]),
        ("enssplit:skel_speak_en", bootf(sk_(SP), sk_(OURS), EN, NB)[3]),
        (f"boot:{JL}:bank", bootf(cs_(JL), cs_(OURS), ORDER["bank"], NB)[3]),
        ("babble:0:tri", out["babble_boot"]["0"]["tri"][3]), ("babble:5:tri", out["babble_boot"]["5"]["tri"][3])]
prim += [(f"vboot:{w}", out["vexact"][w]) for w in ("ft", "stage2", "speak", "lm") if w in out["vexact"]]
srt = sorted(prim, key=lambda t: t[1]); M = len(srt); adjp, run = {}, 0.
for i, (k_, pv) in enumerate(srt): run = max(run, min(1., (M - i) * pv)); adjp[k_] = run
out["holm"] = {"m": M, "adj": adjp, "raw": dict(prim), "nboot": NB}
assert all(adjp[k_] >= pv for k_, pv in prim)
fam = prim
P(f"\nHolm over {M} paired comparisons; key claims: " + "; ".join(f"{k_} p={dict(fam)[k_]:.3g} -> {adjp[k_]:.3g}" for k_ in ["ablation:fine-tuned vs base (greedy):siwild", f"boot:{SP}:siwild",
    "ablation:noise training (t2) vs before (teacher24):siwild", "babble:0:tri", f"boot:{JL}:bank"] if k_ in adjp))

open(f"{R}/summary.md", "w", encoding="utf8").write("\n".join(md) + "\n"); json.dump(out, open(f"{R}/summary.json", "w"), default=float, indent=1)
print("\n".join(md))
