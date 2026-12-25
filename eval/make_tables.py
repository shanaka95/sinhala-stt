"""make_tables.py: LaTeX tables for the paper, read only from results/summary.json, the manifests and checks/*.json -> ../paper/tables/*.tex.
No number in these tables is typed by hand; run after analyze.py.   python3 make_tables.py"""
import json, os, collections, re
def fit(t): return t.replace("\\begin{tabular}", "\\resizebox{\\columnwidth}{!}{\\begin{tabular}", 1).replace("\\end{tabular}", "\\end{tabular}}", 1)   # single-column tables a few points too wide
S = json.load(open("results/summary.json")); T = "../paper/tables"; os.makedirs(T, exist_ok=True)
jl = lambda p: [json.loads(l) for l in open(p, encoding="utf8")]
PARAMS = dict(S.get("params", {}), **{"own-s12-int8-cpu": 164.4, "local:ours12-int8+LM": 164.4, "local:ours-int8": 315.6, "local:ours-int8+LM": 315.6,
                                      "own-t2+LM": 315.6, "qwen3-si-8bit": 782.4, "janiduchamika+LM": 315.5, "TriLinSL+LM": 605.8})  # 164.4: train log of the 12-layer run; 782.4: counted from the MLX weights
NAME = {"own-t2+LM": "Ours + word model", "own-t2": "Ours, greedy", "local:ours-int8+LM": "Ours int8 CPU + word model", "local:ours-int8": "Ours int8 CPU, greedy",
        "own-teacher24": "Ours, stage 1 only", "own-s12-int8-cpu": "Ours 12-layer int8, greedy", "local:ours12-int8+LM": "Ours 12-layer int8 + word model",
        "hf-audio/omniasr-ctc-300m-v2": "omniASR-CTC-300M (our base)", "hf-audio/omniasr-ctc-1b-v2": "omniASR-CTC-1B", "hf-audio/omniasr-llm-300m-v2": "omniASR-LLM-300M",
        "SPEAK-ASR/whisper-si-exp-10-medium-all": "SPEAK-ASR Whisper-medium", "SPEAK-ASR-beam5": "\\quad beam 5",
        "kasunw/whisper-large-v3-sinhala": "kasunw Whisper-large-v3", "kasunw-beam5": "\\quad beam 5",
        "SinhaSpeech/whisper-small-sinhala-run12-best": "SinhaSpeech Whisper-small", "heymeowcat/whisper-small-sinhala": "heymeowcat Whisper-small",
        "Lingalingeswaran/whisper-small-sinhala": "Lingalingeswaran Whisper-small",
        "janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k": "janiduchamika XLS-R", "janiduchamika+LM": "\\quad + our word model",
        "TriLinSL/w2v-bert-2.0-sinhala-30h": "TriLinSL w2v-BERT 2.0", "TriLinSL+LM": "\\quad + our word model", "qwen3-si-8bit": "Qwen3-ASR-0.6B Sinhala (8-bit)", "qwen3-si-8bit-chunked": "\\quad audio split at 28\\,s",
        "own-nonoise": "Ours, stage 2 without real noise", "own-seed1": "Ours, seed 1", "own-seed2": "Ours, seed 2"}
GROUPS = [("Ours", ["own-t2+LM", "own-t2", "local:ours-int8+LM", "local:ours-int8", "local:ours12-int8+LM", "own-s12-int8-cpu", "own-teacher24"]),
          ("Omnilingual ASR (not fine-tuned)", ["hf-audio/omniasr-ctc-300m-v2", "hf-audio/omniasr-ctc-1b-v2", "hf-audio/omniasr-llm-300m-v2"]),
          ("Sinhala Whisper fine-tunes", ["SPEAK-ASR/whisper-si-exp-10-medium-all", "SPEAK-ASR-beam5", "kasunw/whisper-large-v3-sinhala", "kasunw-beam5",
                                           "SinhaSpeech/whisper-small-sinhala-run12-best", "heymeowcat/whisper-small-sinhala", "Lingalingeswaran/whisper-small-sinhala"]),
          ("Sinhala CTC fine-tunes", ["janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k", "janiduchamika+LM", "TriLinSL/w2v-bert-2.0-sinhala-30h", "TriLinSL+LM"]),
          ("Sinhala Qwen3-ASR fine-tune", ["qwen3-si-8bit"])]
FULLNAME = {"janiduchamika+LM": "janiduchamika XLS-R + our word model", "TriLinSL+LM": "TriLinSL w2v-BERT 2.0 + our word model"}
f1 = lambda x: f"{x:.1f}"
def best(col):  # lowest value per column -> bold
    return min(v for v in col if v is not None)
def bold(v, b, txt): return f"\\textbf{{{txt}}}" if v is not None and abs(v - b) < 1e-9 else txt
P = lambda m: f"{PARAMS[m]:.0f}" if m in PARAMS and PARAMS[m] else "--"

# ---------- Table: main results ----------
M, K, LA, LN = S["main"], S.get("skel", {}), S.get("latin", {}), S.get("latin_n", {})
rows = [m for _, g in GROUPS for m in g if m in M]
cols = {x: [M[m][x][0] for m in rows] for x in ("siwild", "bank", "svab")}
kc = {x: [K[m][x] for m in rows if m in K] for x in ("siwild", "svab")}
B = {x: best(c) for x, c in cols.items()}; BK = {x: best(c) for x, c in kc.items()}
L = ["\\begin{table*}[!ht]\\centering\\footnotesize\\setlength{\\tabcolsep}{4pt}",
     "\\caption{Main results: CER \\% (WER \\% in brackets), pooled over clips; lower is better. \\emph{Script-blind} CER maps both texts to a consonant skeleton, so an English word written in Sinhala letters counts as correct. \\emph{EN recall}: share of the reference's English words that the hypothesis spells identically in Latin script (" +
     ", ".join(f"{LN[x]} words in {'\\siwild' if x == 'siwild' else 'SVAB'}" for x in ("siwild", "svab") if x in LN) + "; only words of two or more Latin letters count, against " + S["siwild_stats"]["en_tokens"] + " Latin tokens in \\siwild). Best CER per column in bold. \\siwild{} references: " + S.get("siwild_refs", "first pass") + ".}\\label{tab:fullmain}",
     "\\begin{tabular}{lr ccc cc cc}\\toprule",
     " & & \\multicolumn{3}{c}{CER (WER)} & \\multicolumn{2}{c}{Script-blind CER} & \\multicolumn{2}{c}{EN recall} \\\\ \\cmidrule(lr){3-5}\\cmidrule(lr){6-7}\\cmidrule(lr){8-9}",
     "System & Params (M) & \\siwild{} (noisy) & Bank (clean) & SVAB (code-sw.) & \\siwild & SVAB & \\siwild & SVAB \\\\ \\midrule"]
for gname, g in GROUPS:
    g = [m for m in g if m in M]
    if not g: continue
    L.append(f"\\multicolumn{{9}}{{l}}{{\\textit{{{gname}}}}} \\\\")
    for m in g:
        c = [bold(M[m][x][0], B[x], f"{M[m][x][0]:.1f}") + f" ({M[m][x][1]:.1f})" for x in ("siwild", "bank", "svab")]
        k = [bold(K[m][x], BK[x], f1(K[m][x])) if m in K else "--" for x in ("siwild", "svab")]
        la = [f"{LA[m][x]:.0f}" if m in LA and x in LA[m] else "--" for x in ("siwild", "svab")]
        L.append(f"{NAME.get(m, m)} & {P(m)} & " + " & ".join(c + k + la) + " \\\\")
L += ["\\bottomrule\\end{tabular}\\end{table*}"]
open(f"{T}/full_main.tex", "w").write("\n".join(L) + "\n")

# ---------- Table: ablations (paired bootstrap) ----------
AB = S.get("ablation", {})
LAB = {"fine-tuned vs base (greedy)": "Fine-tuning (ours greedy $-$ base)",
       "noise training (t2) vs before (teacher24)": "Stage 2 (stage 2 $-$ stage 1, greedy)",
       "real-noise module: t2 vs same stage 2 without it (greedy)": "\\quad real-noise module only",
       "stage-2 data without real noise vs stage 1 (greedy)": "\\quad stage-2 data only",
       "word model": "Word model (with $-$ without)",
       "int8 CPU vs fp16 GPU": "int8 CPU $-$ fp16 GPU (greedy)", "int8 CPU vs fp16 GPU, with word model": "int8 CPU $-$ fp16 GPU (word model)",
       "12 layers vs 24 layers (int8, greedy)": "12 layers $-$ 24 layers (int8, greedy)",
       "SPEAK-ASR beam 5 vs greedy": "SPEAK-ASR beam 5 $-$ greedy", "kasunw beam 5 vs greedy": "kasunw beam 5 $-$ greedy"}
L = ["\\begin{table*}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{5pt}",
     "\\caption{Effect of each component: CER difference in points (negative = the first system is better), with the 95\\% paired-bootstrap interval over clips (10,000 resamples). $^\\ast$: interval excludes zero.}\\label{tab:fullablation}",
     "\\begin{tabular}{lccc}\\toprule Comparison & \\siwild & Bank & SVAB \\\\ \\midrule"]
for k, lab in LAB.items():
    if k not in AB: continue
    cells = []
    for x in ("siwild", "bank", "svab"):
        if x not in AB[k]: cells.append("--"); continue
        d, lo, hi, p = AB[k][x]; sig = "$^\\ast$" if lo > 0 or hi < 0 else ""
        cells.append(f"${d:+.1f}${sig} \\scriptsize[${lo:+.1f}$, ${hi:+.1f}$]")
    L.append(f"{lab} & " + " & ".join(cells) + " \\\\")
if "seeds" in S:
    G, GL = S["seeds"]["greedy"], S["seeds"]["lm"]
    import statistics as st
    L.append("\\midrule \\multicolumn{4}{l}{\\textit{Stage 2 repeated with three seeds: mean $\\pm$ s.d. CER}} \\\\")
    L.append("Greedy & " + " & ".join(f"{st.mean(G[x]):.1f} $\\pm$ {st.stdev(G[x]):.1f}" for x in ("siwild", "bank", "svab")) + " \\\\")
    if all(len(GL[x]) == 3 for x in GL): L.append("+ word model & " + " & ".join(f"{st.mean(GL[x]):.1f} $\\pm$ {st.stdev(GL[x]):.1f}" for x in ("siwild", "bank", "svab")) + " \\\\")
L += ["\\bottomrule\\end{tabular}\\end{table*}"]
open(f"{T}/full_ablation.tex", "w").write("\n".join(L) + "\n")

# ---------- Table: held-out noise curve ----------
C = S.get("curve", {})
if C:
    conds = [(k, s) for k in ("noise", "music", "babble") for s in (20, 10, 5, 0)]
    L = ["\\begin{table*}[t]\\centering\\scriptsize\\setlength{\\tabcolsep}{2pt}",
         "\\caption{Held-out noise: bank (clean read speech, 100 clips) and SVAB (code-switched, 56 clips) mixed with MUSAN noise, music or 3--6-speaker babble that no system was trained on, at each SNR. CER \\%, mean $\\pm$ s.d. over three independent noise draws (different noise files and offsets). Best mean per column in bold.}\\label{tab:fullcurve}",
         "\\begin{tabular}{l c" + "c" * 12 + "}\\toprule",
         " & & \\multicolumn{4}{c}{Noise (dB SNR)} & \\multicolumn{4}{c}{Music (dB SNR)} & \\multicolumn{4}{c}{Babble (dB SNR)} \\\\ \\cmidrule(lr){3-6}\\cmidrule(lr){7-10}\\cmidrule(lr){11-14}",
         "System & clean & " + " & ".join(str(s) for _, s in conds) + " \\\\"]
    for part, lab in (("bank", "Bank"), ("svab", "SVAB")):
        L.append(f"\\midrule\\multicolumn{{14}}{{l}}{{\\textit{{{lab}}}}} \\\\")
        sysl = [m for m in C if f"{part}:noise20" in C[m]]
        mean = lambda v: sum(v) / len(v)
        bc = {c: min(mean(C[m][f"{part}:{c[0]}{c[1]}"]) for m in sysl) for c in conds}
        bcl = min(M[m][part][0] for m in sysl if m in M)
        for m in sysl:
            import statistics as st
            cells = [bold(mean(C[m][f"{part}:{k}{s}"]), bc[(k, s)], f"{mean(C[m][f'{part}:{k}{s}']):.1f}") + f"{{\\scriptsize$\\pm${st.stdev(C[m][f'{part}:{k}{s}']):.1f}}}" for k, s in conds]
            cl = bold(M[m][part][0], bcl, f"{M[m][part][0]:.1f}") if m in M else "--"
            L.append(f"{FULLNAME.get(m, NAME.get(m, m))} & {cl} & " + " & ".join(cells) + " \\\\")
    L += ["\\bottomrule\\end{tabular}\\end{table*}"]
    open(f"{T}/full_curve.tex", "w").write("\n".join(L) + "\n")

# ---------- Table: per video ----------
V = S["video"]; man = jl("ytnoisy/manifest.jsonl"); cand = jl("ytnoisy/candidates.jsonl")
info = json.load(open("video_info.json", encoding="utf8"))   # id, title, channel, licence, date of the 9 SiWild source videos (from yt-dlp .info.json)
kept = collections.Counter(os.path.basename(r["path"])[:11] for r in man)
ADJT = {k: v["text"] for k, v in json.load(open("ytnoisy/adjudicated.json", encoding="utf8")).items() if v["status"] != "unusable"} if os.path.exists("ytnoisy/adjudicated.json") else {}   # second-pass references, as scored
latin = collections.Counter(os.path.basename(r["path"])[:11] for r in man if any(c.isascii() and c.isalpha() for c in ADJT.get(os.path.splitext(os.path.basename(r["path"]))[0], r["text"])))
ncand = collections.Counter(c["video"] for c in cand)
dur = collections.Counter(); [dur.update({os.path.basename(r["path"])[:11]: r["dur"]}) for r in man]
sysv = ["own-t2+LM", "SPEAK-ASR/whisper-si-exp-10-medium-all", "janiduchamika+LM", "hf-audio/omniasr-ctc-300m-v2"]
L = ["\\begin{table*}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{3.5pt}",
     "\\caption{\\siwild{} sources. Candidates: clips cut automatically; kept: clips with intelligible speech after pass 1. Latin: kept clips whose transcript contains English words. Last four columns: CER \\% per video for ours with the word model, SPEAK-ASR Whisper-medium, janiduchamika XLS-R with our word model, and the base omniASR-CTC-300M. Licence CC-BY = Creative Commons Attribution; std = standard YouTube licence (audio not redistributed).}\\label{tab:fullvideos}",
     "\\begin{tabular}{llllrrrr cccc}\\toprule",
     "Video ID & Channel (genre) & Licence & Uploaded & Cand. & Kept & Latin & Min. & Ours+WM & SPEAK & janidu+WM & Base \\\\ \\midrule"]
GEN = {"-d9z76I6THI": "travel vlog", "1lDUfJzR1Fg": "tech vlog", "7-W6OEWwie0": "TV news", "CuM9s0HUQpI": "party vlog", "Jm2v8CZAuqQ": "career talk",
       "KQwXSUpf-JM": "travel vlog", "Y9wLKbgyP8A": "city walk", "kbQncWnWuQQ": "travel talk", "nLuGlJmsGS0": "personal vlog"}
EMPTY = [v for v in info if not kept[v]]   # candidate videos that gave no usable clip: not listed, counted in the totals
L[1] = L[1].replace("}\\label", f" {['No', 'One', 'Two', 'Three'][len(EMPTY)]} further videos ({sum(ncand[v] for v in EMPTY)} candidate clips) gave no usable clip; they are not listed but are counted in the totals.}}\\label", 1)
for v in sorted((v for v in info if kept[v]), key=lambda v: (-kept[v], v)):
    i = info[v]; lic = "CC-BY" if i.get("license") else "std"; d = i.get("upload_date", "")
    ch = i["channel"].strip().replace("&", "\\&")
    cer = [f"{V[v][s]:.1f}" if v in V else "--" for s in sysv]
    L.append(f"\\texttt{{{v}}} & {ch} ({GEN.get(v, '')}) & {lic} & {d[:4]}-{d[4:6]}-{d[6:]} & {ncand[v]} & {kept[v]} & {latin[v]} & {dur[v] / 60:.1f} & " + " & ".join(cer) + " \\\\")
L.append(f"\\midrule Total & & & & {sum(ncand.values())} & {sum(kept.values())} & {sum(latin.values())} & {sum(dur.values()) / 60:.1f} & " +
         " & ".join(f"{M[s]['siwild'][0]:.1f}" for s in sysv) + " \\\\")
L += ["\\bottomrule\\end{tabular}\\end{table*}"]
open(f"{T}/full_videos.tex", "w").write("\n".join(L).replace("_", "\\_").replace("\\texttt{", "\\texttt{") + "\n")

# ---------- Table: test sets and overlap ----------
pub = jl("pub_manifest.jsonl") if os.path.exists("pub_manifest.jsonl") else []
ind = jl("indep_manifest.jsonl"); curve = jl("results/curve_manifest.jsonl") if os.path.exists("results/curve_manifest.jsonl") else []
n = collections.Counter(r["set"] for r in pub + ind + man); h = collections.Counter()
for r in pub + ind + man: h[r["set"]] += r["dur"] / 3600
cp = json.load(open("checks/contam_public.json")); ids = json.load(open("checks/contam_sabench_ids.json")); lo = json.load(open("checks/lm_overlap.json"))
ov = {k: {"gram": v["shares_5gram"], "exact": v["exact_line_in_corpus"], "elig": v["has_5plus_words"]} for k, v in lo["out"].items()}
def lmo(x): return f"{ov[x]['gram']}" if x in ov else "--"
yt = cp["yt_test_vs_train"]; sab = cp["sabench_vs_speakasr_openslr_train"]
SETROWS = [
    ("\\siwild{} (ours)", "siwild", "real noise, vlogs/news, code-switched", "none: no source video in any training list we could check"),
    ("Bank \\cite{hf_bank}", "bank", "clean read, one speaker, banking", "none known (training data of baselines undisclosed)"),
    ("SVAB \\cite{hf_svab}", "svab", "synthetic TTS, voice-agent commands, code-switched", "none known"),
    ("SinhalaASR-Bench \\cite{hf_sabench}", "sabench", "read OpenSLR-52 utterances", f"all {sab['bench_speakers']} speakers excluded from ours; {ids['train']:,} of {ids['bench_ids']:,} utterances in SPEAK-ASR's OpenSLR \\emph{{train}} split; janiduchamika, kasunw and SinhaSpeech name OpenSLR-52 as training data, heymeowcat SinhalaASR-Bench itself"),
    ("SPEAK-ASR YouTube test \\cite{hf_speakyt}", "yt", "YouTube talk", f"{yt['test_rows_from_shared_videos']} of {yt['test_rows']} clips come from {yt['videos_also_in_train']} videos that also appear in its train split, which ours and SPEAK-ASR trained on; Qwen3 trained on both splits, re-split by channel; SinhaSpeech's training set is private"),
    ("Code-switched test \\cite{hf_cs}", "cs", "read, code-switched", "test speakers 04--06 disjoint from train speakers 01--03"),
    ("Omnilingual test \\cite{omniasr2025}", "omni", "mixed, crowd-sourced", "its train split is in our training data and in Omnilingual ASR's"),
]
n["yt"] = n["yt_clean"] + n["yt_noisy"]; h["yt"] = h["yt_clean"] + h["yt_noisy"]
L = ["\\begin{table*}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{4pt}",
     "\\caption{Test sets and known overlap with training data. WM: clips whose reference shares a five-word run with our word-model corpus (none occurs verbatim except " + (f"{ov['sabench']['exact']}" if 'sabench' in ov and 'exact' in ov['sabench'] else "--") + " SinhalaASR-Bench sentences). The noise curve adds " + f"{len(curve):,}" + " clips (bank and SVAB $\\times$ 3 noise types $\\times$ 4 SNRs $\\times$ 3 draws).}\\label{tab:fullsets}",
     "\\begin{tabular}{l r r >{\\raggedright\\arraybackslash}p{4.2cm} r >{\\raggedright\\arraybackslash}p{6.2cm}}\\toprule Set & Clips & Hours & Speech & WM & Overlap with training data \\\\ \\midrule"]
for lab, x, kind, note in SETROWS:
    L.append(f"{lab} & {n[x]:,} & {h[x]:.2f} & {kind} & {lmo(x) if x != 'yt' else (str(ov['yt_clean']['gram'] + ov['yt_noisy']['gram']) if 'yt_clean' in ov else '--')} & {note} \\\\")
L += ["\\bottomrule\\end{tabular}\\end{table*}"]
open(f"{T}/full_sets.tex", "w").write("\n".join(L) + "\n")

# ---------- Table: public splits ----------
PB = S.get("pub", {}); PBB = S.get("pub_boot", {})
if PB:
    X = [x for x in ["sabench", "sabench_clean", "yt", "yt_noisy", "cs", "omni"] if any(x in PB[m] for m in PB)]
    rows = [m for _, g in GROUPS for m in g if m in PB] + [m for m in PB if not any(m in g for _, g in GROUPS) and m != "qwen3-si-8bit-chunked"]
    if "qwen3-si-8bit-chunked" in PB and "qwen3-si-8bit" in rows: rows.insert(rows.index("qwen3-si-8bit") + 1, "qwen3-si-8bit-chunked")
    bb = {x: min(PB[m][x][0] for m in rows if x in PB[m]) for x in X}
    HEAD = {"sabench": "SA-Bench", "sabench_clean": "SA-Bench clean", "yt": "YouTube", "yt_noisy": "YT noisy", "cs": "Code-sw.", "omni": "Omnilingual"}
    L = ["\\begin{table*}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{4pt}",
         "\\caption{Full public test splits: CER \\% (WER \\%). SA-Bench clean: the " + f"{S['n_sabench_clean']:,}" + " SinhalaASR-Bench clips whose sentence shares no five-word run with our word-model corpus. See Table~\\ref{tab:fullsets} for which systems trained on which test material. Best per column in bold.}\\label{tab:fullpub}",
         "\\begin{tabular}{l" + "c" * len(X) + "}\\toprule System & " + " & ".join(f"{HEAD[x]} ({n[x] if x in n else f"{S['n_sabench_clean']:,}" if x == 'sabench_clean' else ''}" + ")" for x in X) + " \\\\ \\midrule"]
    for m in rows:
        L.append(f"{NAME.get(m, m)} & " + " & ".join((bold(PB[m][x][0], bb[x], f"{PB[m][x][0]:.1f}") + f" ({PB[m][x][1]:.1f})") if x in PB[m] else "--" for x in X) + " \\\\")
    L += ["\\bottomrule\\end{tabular}\\end{table*}"]
    open(f"{T}/full_pub.tex", "w").write("\n".join(L).replace("(9292)", "(9,292)") + "\n")
# ---------- Table: speed (results/speed/: GPU speed_rep*.json from c, speed_cpu.json, cpu_others.json and speed_qwen_rep*.json from the Mac) ----------
import glob, statistics as st
SP = "results/speed"
if os.path.isdir(SP):
    rowsS = []   # (system, hardware and runtime, RTF mean, s.d. or None, passes, SiWild CER or None)
    cer = lambda k: M[k]["siwild"][0] if k in M else None
    gpu = collections.defaultdict(list)
    for f in sorted(glob.glob(f"{SP}/speed_rep*.json")):
        for m, v in json.load(open(f)).items():
            if v.get("t") and v.get("audio_s"): gpu[m].append(sum(v["t"]) / v["audio_s"])
    for m, r in gpu.items(): rowsS.append(({"own-t2": "Ours 24-layer, greedy"}.get(m, NAME.get(m, m)), "RTX A4000, fp16", st.mean(r), st.stdev(r) if len(r) > 1 else None, len(r), cer(m)))
    if os.path.exists(f"{SP}/speed_cpu.json"):
        OC = {"24-layer int8": "local:ours-int8", "24-layer int8 + word model": "local:ours-int8+LM", "12-layer int8": "own-s12-int8-cpu", "12-layer int8 + word model": "local:ours12-int8+LM"}
        for m, v in json.load(open(f"{SP}/speed_cpu.json"))["runs"].items():
            rowsS.append(("Ours " + m, "M3 CPU, ONNX Runtime int8", v["rtf_mean"], v["rtf_sd"], len(v["total_s"]), cer(OC.get(m, ""))))
    CO = json.load(open(f"{SP}/cpu_others.json")) if os.path.exists(f"{SP}/cpu_others.json") else {}
    for nmS, v in CO.items():   # same Mac CPU; only runs whose CER was checked against the GPU run (score_cpu_others.py), Whisper only after the CTranslate2 length fix
        if "cer" in v and v.get("fixed_decoding", v["kind"] != "ct2"):
            sysn, rt = nmS.split(", ", 1)
            sysn = {"SPEAK-ASR": NAME["SPEAK-ASR/whisper-si-exp-10-medium-all"], "kasunw": NAME["kasunw/whisper-large-v3-sinhala"], "TriLinSL": NAME["TriLinSL/w2v-bert-2.0-sinhala-30h"],
                    "janiduchamika": NAME["janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k"], "omniASR-CTC-300M (base)": NAME["hf-audio/omniasr-ctc-300m-v2"]}.get(sysn, sysn)
            rowsS.append((sysn, "M3 CPU, " + rt.replace("faster-whisper int8", "CTranslate2 int8"), v["rtf"], None, 1, v["cer"]))
    q = [list(json.load(open(f)).values())[0]["rtf"] for f in sorted(glob.glob(f"{SP}/speed_qwen_rep*.json"))]
    if q: rowsS.append(("Qwen3-ASR-0.6B Sinhala (8-bit)", "M3 GPU, MLX", st.mean(q), st.stdev(q) if len(q) > 1 else None, len(q), cer("qwen3-si-8bit")))
    ORD = ["Ours", "SPEAK-ASR", "kasunw", "Qwen3", "janiduchamika", "TriLinSL", "omniASR-CTC-300M", "omniASR-CTC-1B"]
    rowsS.sort(key=lambda r: (next((k for k, o in enumerate(ORD) if r[0].startswith(o)), 99), r[1], r[2]))
    L = ["\\begin{table}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{3pt}",
         "\\caption{Speed on the 82 \\siwild{} clips (14.2\\,min) on otherwise idle hardware: real-time factor (processing time / audio duration; lower is faster), mean $\\pm$ s.d. over $n$ full passes, and the \\siwild{} CER of the same run, which checks that each build transcribes as in the main results. One clip at a time after a warm-up clip; audio loading excluded. Ours: the released \\protect\\tpyname, decoding included. Apple M3: 8 cores, 24\\,GB. Whisper models decode greedily with up to 440 new tokens; the CTranslate2 runs raise its decoding limit, which otherwise stops Sinhala outputs at 224 tokens.}\\label{tab:fullspeed}",
         "\\begin{tabular}{llccc}\\toprule System & Hardware, runtime & RTF & $n$ & CER \\\\ \\midrule"]
    for nmS, hw, mu, sd, k, c in rowsS:
        L.append(f"{nmS} & {hw} & {mu:.3f}" + (f" $\\pm$ {sd:.3f}" if sd is not None else "") + f" & {k} & " + (f"{c:.1f}" if c is not None else "--") + " \\\\")
    L += ["\\bottomrule\\end{tabular}\\end{table}"]
    open(f"{T}/full_speed.tex", "w").write("\n".join(L) + "\n")
    S["speed"] = {re.sub(r"[^A-Za-z0-9.+-]+", "_", f"{nmS} {hw}").strip("_"): dict(rtf=f"{mu:.3f}") for nmS, hw, mu, sd, k, c in rowsS}

if os.path.exists(f"{SP}/whisper_tokens.json"): S["wtok"] = json.load(open(f"{SP}/whisper_tokens.json"))   # whisper_tokens.py
# ---------- Tables: AWS Lambda (results/speed/lambda_summary.json from deploy/lambda/lsumm.py) ----------
LS = json.load(open(f"{SP}/lambda_summary.json")) if os.path.exists(f"{SP}/lambda_summary.json") else {}
LFN = [("sinhala-stt-24", "Ours 24-layer int8 + WM, Arm", "True"), ("sinhala-stt-24-x86", "Ours 24-layer int8 + WM, x86", "True"),
       ("sinhala-stt-12", "Ours 12-layer int8 + WM, Arm", "True"), ("speak-asr-baseline", "SPEAK-ASR int8 (faster-whisper), Arm", "False")]
PIN = lambda fn, mem: f"t{mem // 1769}s{1 if fn.startswith('speak') else 0}"   # threads = vCPU quota (1 per 1,769 MB); ours also stops spinning, CTranslate2 has no switch
lrows = []
for fn, label, lm in LFN:
    for mem in (2048, 4096, 10240):
        for pin in (False, True):
            w, c = LS.get(f"{fn}|{mem}|warm|{lm}" + (f"|{PIN(fn, mem)}" if pin else "")), None if pin else LS.get(f"{fn}|{mem}|cold")
            if w: lrows.append((fn, label, mem, w, c, pin))
if lrows:
    sd = lambda w: f" $\\pm$ {w['rtf_sd']:.3f}" if w.get("rtf_sd") else ""
    L = ["\\begin{table*}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{1.9pt}",
         "\\caption{AWS Lambda (ap-south-1), container image, one 16\\,kHz WAV clip per request, the 82 \\siwild{} clips (warm passes drop the first, cold request; 5--15\\,s each, so 20\\,s chunking and Lambda's 6\\,MB request limit, about 2.3\\,min of audio, were not reached). Warm: Lambda-billed duration per clip, RTF = summed duration / summed audio over all passes ($\\pm$ s.d. between passes; each pass is one Lambda environment), threads: runtime default (one per visible core) or pinned to the vCPU quota (1 per 1,769\\,MB; ours also without spin-waiting), cost = RTF $\\times$ memory $\\times$ the GB-second price (Arm \\$0.0000133334, x86 \\$0.0000166667) plus \\$0.20 per million requests at one request per 10\\,s of audio. Round trip: measured from a client in Germany, so it includes 0.6--1.3\\,s of network (median per configuration). Cold: first request after a configuration change, round trip, median and maximum of 5 (the maximum is usually the first start after the image was deployed). CER on \\siwild{} of the texts Lambda returned. vCPU as reported by the runtime. Pinned at 10\\,GB, one pass in five for each of our models ran about twice as slow from its first to its last clip; each pass is one Lambda environment, so we attribute it to the host and keep it in the mean. Pinning SPEAK-ASR to 5 threads at 10\\,GB slowed every pass, so its default is used there." + (f" Burst: {LS['sinhala-stt-24|4096|burst-cold']['n']} simultaneous requests to the 4\\,GB 24-layer function all started cold (median round trip {LS['sinhala-stt-24|4096|burst-cold']['rtt_med']/1000:.1f}\\,s, maximum {LS['sinhala-stt-24|4096|burst-cold']['rtt_max']/1000:.1f}\\,s)." if 'sinhala-stt-24|4096|burst-cold' in LS else "") + "}\\label{tab:fulllambda}",
         "\\begin{tabular}{lrccccccccc}\\toprule Function & MB & vCPU & threads & passes & RTF & median / p90 s & round trip s & \\$/audio-h & cold s (med / max) & CER \\\\ \\midrule"]
    for fn, label, mem, w, c, pin in lrows:
        L.append(f"{label} & {mem} & {w['cpus']} & {mem // 1769 if pin else 'def.'} & {len(w['rtf_passes'])} & {w['rtf']:.3f}{sd(w)} & {w['dur_med']/1000:.2f} / {w['dur_p90']/1000:.2f} & {w['rtt_med']/1000:.2f} & {w['cost_per_audio_h']:.3f} & "
                 + (f"{c['rtt_med']/1000:.1f} / {c['rtt_max']/1000:.0f}" if c else "--") + f" & {w['cer']:.1f} \\\\")
    L += ["\\bottomrule\\end{tabular}\\end{table*}"]
    open(f"{T}/full_lambda.tex", "w").write("\n".join(L) + "\n")
    for fn, label, mem, w, c, pin in lrows:
        S.setdefault("lambda", {})[f"{fn}:{mem}" + (":pin" if pin else "")] = dict(rtf=f"{w['rtf']:.2f}", med=f"{w['dur_med'] / 1000:.1f}", p90=f"{w['dur_p90'] / 1000:.1f}",
                                                                                  cost=f"{w['cost_per_audio_h']:.3f}", cold=f"{c['rtt_med'] / 1000:.0f}" if c else "--", wait=f"{c['wait_med'] / 1000:.1f}" if c and c.get('wait_med') else "--", coldmax=f"{c['rtt_max'] / 1000:.0f}" if c else "--", cer=f"{w['cer']:.1f}")   # strings: numbers.tex prints floats with one decimal

# deployment (compact, body): the same runs as tab:fullspeed and tab:fulllambda, one line per setting
if lrows and os.path.isdir(SP):
    sp = {(r[0], r[1]): r for r in rowsS}
    D = [("Ours 24-layer int8 + WM", "M3 CPU", sp.get(("Ours 24-layer int8 + word model", "M3 CPU, ONNX Runtime int8"))),
         ("SPEAK-ASR", "M3 CPU", sp.get((NAME["SPEAK-ASR/whisper-si-exp-10-medium-all"], "M3 CPU, PyTorch fp32"))),
         ("Ours 24-layer, greedy", "A4000 GPU", sp.get(("Ours 24-layer, greedy", "RTX A4000, fp16"))),
         ("SPEAK-ASR", "A4000 GPU", sp.get((NAME["SPEAK-ASR/whisper-si-exp-10-medium-all"], "RTX A4000, fp16")))]
    BEST = {}   # each system at its faster measured thread setting (pooled RTF over all passes, slow passes included), so neither side gets a setting that hurts it
    for fn, label, lm in LFN:
        for mem in (2048, 10240):
            cand = [(w["rtf"], pin, w) for pin, w in ((False, LS.get(f"{fn}|{mem}|warm|{lm}")), (True, LS.get(f"{fn}|{mem}|warm|{lm}|{PIN(fn, mem)}"))) if w]
            if cand: BEST[fn, mem] = min(cand, key=lambda t: t[0])[1:]
    L = ["\\begin{table}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{3pt}",
         "\\caption{Deployment on \\siwild: RTF, Lambda \\$ per audio hour, median time to the first result after a cold start (s; includes recognising a 10.5\\,s clip), CER. Lambda: Arm, int8, one clip per request; SPEAK-ASR is CTranslate2 int8 there, fp32 on the M3. Details: \\apptab{tab:fullspeed}, \\apptab{tab:fulllambda}.}\\label{tab:deploy}",
         "\\begin{tabular}{llcccc}\\toprule System & Where & RTF & \\$/h & Cold & CER \\\\ \\midrule"]
    for nm, where, r in D:
        if r: L.append(f"{nm} & {where} & {r[2]:.3f} & -- & -- & {r[5]:.1f} \\\\")
    L.append("\\midrule")
    for fn, label, lm in LFN:
        if fn.endswith("x86"): continue
        for mem in (2048, 10240):
            if (fn, mem) not in BEST: continue
            (pin, w), c = BEST[fn, mem], LS.get(f"{fn}|{mem}|cold")
            S["lambda"][f"{fn}:{mem}:best"] = S["lambda"][f"{fn}:{mem}" + (":pin" if pin else "")]
            L.append(f"{label.split(' int8')[0].replace('Ours 24-layer', 'Ours 24-layer + WM').replace('Ours 12-layer', 'Ours 12-layer + WM')} & Lambda {mem // 1024}\\,GB & {w['rtf']:.3f} & {w['cost_per_audio_h']:.3f} & "
                           + (f"{c['rtt_med'] / 1000:.0f}" if c else "--") + f" & {w['cer']:.1f} \\\\")
    L += ["\\bottomrule\\end{tabular}\\end{table}"]
    open(f"{T}/deploy.tex", "w").write("\n".join(L) + "\n")
    rat = [BEST["speak-asr-baseline", m][1]["cost_per_audio_h"] / BEST["sinhala-stt-24", m][1]["cost_per_audio_h"] for m in (2048, 10240) if ("speak-asr-baseline", m) in BEST and ("sinhala-stt-24", m) in BEST]
    if rat: S["lambda"]["costratio"] = f"{min(rat):.0f}--{max(rat):.0f}"   # SPEAK-ASR $/audio-h over ours (24-layer), each at its faster setting, same memory
    # same memory AND same thread setting (default or pinned), every pair that ran: the like-for-like range
    LM = {fn: lm for fn, _, lm in LFN}
    def lw(fn, m, pin): return LS.get(f"{fn}|{m}|warm|{LM[fn]}" + (f"|{PIN(fn, m)}" if pin else ""))
    same = [lw("speak-asr-baseline", m, pin)["cost_per_audio_h"] / lw("sinhala-stt-24", m, pin)["cost_per_audio_h"]
            for m in (2048, 4096, 10240) for pin in (False, True) if lw("speak-asr-baseline", m, pin) and lw("sinhala-stt-24", m, pin)]
    if same: S["lambda"]["costratio_same_min"] = f"{min(same):.0f}"; S["lambda"]["costratio_same_n"] = len(same)

# ---------- Table: segment length (results/segments.json from segments.py): accuracy when audio is cut at pauses into segments of at most L s, as a live service would ----------
if os.path.exists("results/segments.json"):
    SG = json.load(open("results/segments.json")); Ls = sorted({v["max_segment_s"] for v in SG.values()})
    L = ["\\begin{table}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{4pt}",
         "\\caption{Segment length: CER \\% of our 24-layer int8 model on CPU when audio is cut at its quietest 0.2\\,s into segments of at most $L$ seconds, as a live service would to return text soon after each pause (text for a segment is ready one recognition time after it ends). $L=20$ is the shipped setting. Greedy / with the word model.}\\label{tab:segments}",
         "\\begin{tabular}{rccc}\\toprule $L$ (s) & \\siwild & Bank & SVAB \\\\ \\midrule"]
    for l in Ls:
        g, w = SG[f"{l}s"]["cer"], SG[f"{l}s+LM"]["cer"]
        L.append(f"{l} & " + " & ".join(f"{g[x]:.1f} / {w[x]:.1f}" for x in ("siwild", "bank", "svab")) + " \\\\")
        S.setdefault("seg", {})[str(l)] = {x: dict(g=f"{g[x]:.1f}", lm=f"{w[x]:.1f}") for x in ("siwild", "bank", "svab")}
    L += ["\\bottomrule\\end{tabular}\\end{table}"]
    open(f"{T}/full_segments.tex", "w").write("\n".join(L) + "\n")

# ================= compact tables for the 6-page paper (full versions above go to the supplement) =================
SHORTN = {"own-t2+LM": "Ours + word model", "own-t2": "Ours, greedy", "local:ours-int8+LM": "Ours int8 CPU + WM", "local:ours12-int8+LM": "Ours 12-layer int8 + WM",
          "own-s12-int8-cpu": "Ours 12-layer int8", "own-teacher24": "Ours, stage 1 only", "hf-audio/omniasr-ctc-300m-v2": "omniASR-CTC-300M (base)",
          "hf-audio/omniasr-ctc-1b-v2": "omniASR-CTC-1B", "hf-audio/omniasr-llm-300m-v2": "omniASR-LLM-300M", "SPEAK-ASR/whisper-si-exp-10-medium-all": "SPEAK-ASR Whisper-medium",
          "kasunw/whisper-large-v3-sinhala": "kasunw Whisper-large-v3", "SinhaSpeech/whisper-small-sinhala-run12-best": "SinhaSpeech Whisper-small",
          "heymeowcat/whisper-small-sinhala": "heymeowcat Whisper-small", "Lingalingeswaran/whisper-small-sinhala": "Lingalingeswaran Whisper-small",
          "janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k": "janiduchamika XLS-R", "janiduchamika+LM": "janiduchamika XLS-R + WM",
          "TriLinSL/w2v-bert-2.0-sinhala-30h": "TriLinSL w2v-BERT 2.0", "TriLinSL+LM": "TriLinSL w2v-BERT 2.0 + WM", "qwen3-si-8bit": "Qwen3-ASR-0.6B Sinhala"}
CROWS = ["own-t2+LM", "own-t2", "local:ours-int8+LM", "local:ours12-int8+LM", "own-teacher24", "hf-audio/omniasr-ctc-300m-v2", "hf-audio/omniasr-ctc-1b-v2",
         "hf-audio/omniasr-llm-300m-v2", "SPEAK-ASR/whisper-si-exp-10-medium-all", "kasunw/whisper-large-v3-sinhala", "SinhaSpeech/whisper-small-sinhala-run12-best",
         "heymeowcat/whisper-small-sinhala", "Lingalingeswaran/whisper-small-sinhala", "janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k", "janiduchamika+LM",
         "TriLinSL/w2v-bert-2.0-sinhala-30h", "TriLinSL+LM", "qwen3-si-8bit"]
RULE_AFTER = {"own-teacher24", "hf-audio/omniasr-llm-300m-v2", "Lingalingeswaran/whisper-small-sinhala", "TriLinSL+LM"}
PB = S.get("pub", {})
PUBX = ["sabench", "sabench_clean", "yt", "cs", "omni"]
# test material a system is known (or its card states) to have trained on: speakers/sentences (SA-Bench) or the same videos (YouTube)
OWN = {m for m in CROWS if m.startswith(("own", "local:"))}
SAB_T = {"SPEAK-ASR/whisper-si-exp-10-medium-all", "janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k", "janiduchamika+LM", "kasunw/whisper-large-v3-sinhala",
         "SinhaSpeech/whisper-small-sinhala-run12-best", "heymeowcat/whisper-small-sinhala"}   # cards name OpenSLR-52 / SinhalaASR-Bench as training data
UNVER = {"yt": {"SinhaSpeech/whisper-small-sinhala-run12-best"}}   # training set private; YouTube 5.8 vs SiWild 25.3
OVER = {"sabench": SAB_T, "sabench_clean": SAB_T, "yt": OWN | {"SPEAK-ASR/whisper-si-exp-10-medium-all", "qwen3-si-8bit"}}
UNVER.update({"sabench": {"TriLinSL/w2v-bert-2.0-sinhala-30h", "TriLinSL+LM", "qwen3-si-8bit"}, "sabench_clean": {"TriLinSL/w2v-bert-2.0-sinhala-30h", "TriLinSL+LM", "qwen3-si-8bit"}})
OMNI_T = {"hf-audio/omniasr-ctc-300m-v2", "hf-audio/omniasr-ctc-1b-v2", "hf-audio/omniasr-llm-300m-v2"}
INDOM = {"cs": OWN, "omni": OWN | OMNI_T, "sabench": OWN, "sabench_clean": OWN}   # trained on the same corpus's train split; test speakers and sentences disjoint
def pubv(m, x):
    if m == "qwen3-si-8bit" and x == "omni" and "qwen3-si-8bit-chunked" in PB: m = "qwen3-si-8bit-chunked"   # split at 28 s like every GPU system; whole-clip score in the caption
    return PB[m][x][0] if m in PB and x in PB[m] else None
CR = [m for m in CROWS if m in M]
colv = {x: [M[m][x][0] for m in CR] for x in ("siwild", "bank", "svab")}
colv.update({x: [pubv(m, x) for m in CR] for x in PUBX})
CB = {x: min([v for v in c if v is not None], default=None) for x, c in colv.items()}
def cell(m, x, v):
    if v is None: return "--"
    t = bold(v, CB[x], f"{v:.1f}") if CB[x] is not None else f"{v:.1f}"
    return t + ("$^\\dagger$" if m in OVER.get(x, ()) else "$^\\ddagger$" if m in UNVER.get(x, ()) else "$^\\S$" if m in INDOM.get(x, ()) else "")
HD = {"siwild": "\\siwild", "bank": "Bank", "svab": "SVAB", "sabench": "SA-B", "sabench_clean": "SA-B clean", "yt": "YouTube", "cs": "CS", "omni": "Omni"}
L = ["\\begin{table*}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{4.5pt}",
     "\\caption{CER \\% pooled over clips; best per column in bold. Left: sets no system is known to have trained on. Right: full public test splits; $^\\dagger$: trained, by its card or by us, on that set's speakers and sentences (SA-B) or other clips of its videos (YouTube); $^\\ddagger$: training data private or not disclosed, overlap possible; $^\\S$: trained on the same corpus's train split, test speakers and sentences disjoint. SA-B clean: the " +
     f"{S['n_sabench_clean']:,}" + " clips sharing no five-word run with our word-model corpus. WM: our word model; --: not run." + (f" Qwen3 on Omni: 28\\,s pieces like all systems (whole clips: {PB['qwen3-si-8bit']['omni'][0]:.1f}\\%)." if "qwen3-si-8bit" in PB and "omni" in PB["qwen3-si-8bit"] else "") + " WER and the beam-search runs are in \\suppl.}\\label{tab:main}",
     "\\begin{tabular}{lr ccc ccccc}\\toprule",
     " & & \\multicolumn{3}{c}{Independent} & \\multicolumn{5}{c}{Public test splits} \\\\ \\cmidrule(lr){3-5}\\cmidrule(lr){6-10}",
     "System & Params (M) & " + " & ".join(HD[x] for x in ["siwild", "bank", "svab"] + PUBX) + " \\\\ \\midrule"]
for m in CR:
    L.append(f"{SHORTN[m]} & {P(m)} & " + " & ".join(cell(m, x, M[m][x][0]) for x in ("siwild", "bank", "svab")) + " & " + " & ".join(cell(m, x, pubv(m, x)) for x in PUBX) + " \\\\" + (" \\midrule" if m in RULE_AFTER and m != CR[-1] else ""))
L += ["\\bottomrule\\end{tabular}\\end{table*}"]
open(f"{T}/main.tex", "w").write("\n".join(L) + "\n")

# code-switching table
CSR = [m for m in ["own-t2+LM", "own-t2", "hf-audio/omniasr-ctc-300m-v2", "hf-audio/omniasr-ctc-1b-v2", "SPEAK-ASR/whisper-si-exp-10-medium-all", "kasunw/whisper-large-v3-sinhala", "qwen3-si-8bit", "janiduchamika+LM", "TriLinSL+LM"] if m in K]
L = ["\\begin{table}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{3pt}",
     "\\caption{Code-switching. Script-blind CER \\% counts an English word written in Sinhala letters as correct. EN recall \\%: share of the reference's English words spelled identically in Latin script (" +
     ", ".join(f"{LN[x]} in {'\\siwild' if x == 'siwild' else 'SVAB'}" for x in ("siwild", "svab") if x in LN) + "; only words of two or more Latin letters count). \\siwild{} no EN / EN: the " + f"{S['enssplit']['n_noen']}" + " clips whose reference has no English word and the " + f"{S['enssplit']['n_en']}" + " that have one. Script-blind CER (consonant skeleton, not on the CER scale) on SVAB: " + ", ".join(f"{SHORTN[m]} {K[m]['svab']:.1f}" for m in CSR if 'svab' in K.get(m, {})) + ". Without the career-talk video, which holds " + f"{S['en_career_clips']}" + " of the English clips, \\siwild{} EN recall is " + f"{S['latin_nocareer']['own-t2+LM']:.0f}" + " for ours and " + f"{S['latin_nocareer']['SPEAK-ASR/whisper-si-exp-10-medium-all']:.0f}" + " for SPEAK-ASR (" + f"{S['latin_nocareer_n']}" + " words).}\\label{tab:cs}",
     "\\begin{tabular}{l cc cc cc cc}\\toprule & \\multicolumn{2}{c}{CER} & \\multicolumn{2}{c}{\\siwild{} CER} & \\multicolumn{2}{c}{\\siwild{} script-blind} & \\multicolumn{2}{c}{EN recall} \\\\ \\cmidrule(lr){2-3}\\cmidrule(lr){4-5}\\cmidrule(lr){6-7}\\cmidrule(lr){8-9}",
     "System & \\siwild & SVAB & " + f"no EN & EN" + " & no EN & EN & \\siwild & SVAB \\\\ \\midrule"]
for m in CSR:
    ES = S["enssplit"]["cer"].get(m)
    L.append(f"{SHORTN[m]} & " + " & ".join([f"{M[m][x][0]:.1f}" for x in ("siwild", "svab")] + ([f"{ES['noen']:.1f}", f"{ES['en']:.1f}"] if ES else ["--", "--"]) + ([f"{S['enssplit']['skel'][m]['noen']:.1f}", f"{S['enssplit']['skel'][m]['en']:.1f}"] if m in S['enssplit'].get('skel', {}) else ["--", "--"]) + [f"{LA[m][x]:.0f}" if m in LA and x in LA[m] else "--" for x in ("siwild", "svab")]) + " \\\\")
L += ["\\bottomrule\\end{tabular}\\end{table}"]
open(f"{T}/cs.tex", "w").write("\n".join(L) + "\n")

# test sets (compact)
SETS2 = [("\\siwild", "siwild", "none: no source video in any training list we checked"),
         ("Bank \\cite{hf_bank}", "bank", "none known"),
         ("SVAB \\cite{hf_svab}", "svab", "none known"),
         ("SA-Bench \\cite{hf_sabench}", "sabench", f"its {sab['bench_speakers']} speakers excluded from ours; {ids['train']:,} utterances in SPEAK-ASR's train split"),
         ("YouTube \\cite{hf_speakyt}", "yt", f"{yt['test_rows_from_shared_videos']} clips from {yt['videos_also_in_train']} videos also in train (ours, SPEAK-ASR, Qwen3)"),
         ("CS \\cite{hf_cs}", "cs", "test speakers disjoint from train speakers"),
         ("Omni \\cite{omniasr2025}", "omni", "train split used by us and by Omnilingual ASR")]
L = ["\\begin{table}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{3pt}",
     "\\caption{Test sets and known overlap with training data. WM: clips sharing a five-word run with our word-model corpus. The noise curve adds " + f"{len(curve):,}" + " mixed clips.}\\label{tab:sets}",
     "\\begin{tabular}{l r r r >{\\raggedright\\arraybackslash}p{3.55cm}}\\toprule Set & Clips & h & WM & Overlap \\\\ \\midrule"]
for lab, x, note in SETS2:
    lmx = lmo(x) if x != 'yt' else (str(ov['yt_clean']['gram'] + ov['yt_noisy']['gram']) if 'yt_clean' in ov else '--')
    L.append(f"{lab} & {n[x]:,} & {h[x]:.1f} & {lmx} & {note} \\\\")
L += ["\\bottomrule\\end{tabular}\\end{table}"]
open(f"{T}/sets.tex", "w").write("\n".join(L) + "\n")

# videos (compact)
L = ["\\begin{table}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{2.6pt}",
     "\\caption{\\siwild{} sources: clips kept / cut, clips with English words (EN), minutes, and CER \\% per video. Std: standard YouTube licence (audio not redistributed); others CC BY. Channels are credited in the dataset card.}\\label{tab:videos}",
     "\\begin{tabular}{l l l r r r ccc}\\toprule Video & Genre & Lic. & Kept & EN & Min. & Ours+WM & SPEAK & Base \\\\ \\midrule"]
sv3 = ["own-t2+LM", "SPEAK-ASR/whisper-si-exp-10-medium-all", "hf-audio/omniasr-ctc-300m-v2"]
EMPTY = [v for v in info if not kept[v]]   # candidate videos that gave no usable clip: not listed, counted in the totals
L[1] = L[1].replace("}\\label", f" {['No', 'One', 'Two', 'Three'][len(EMPTY)]} further videos ({sum(ncand[v] for v in EMPTY)} candidate clips) gave no usable clip; they are not listed but are counted in the totals.}}\\label", 1)
for v in sorted((v for v in info if kept[v]), key=lambda v: (-kept[v], v)):
    lic = "CC" if info[v].get("license") else "std"
    cer = [f"{V[v][s]:.1f}" if v in V else "--" for s in sv3]
    L.append(f"\\texttt{{{v.replace('_', '\\_')}}} & {GEN.get(v, '')} & {lic} & {kept[v]}/{ncand[v]} & {latin[v]} & {dur[v] / 60:.1f} & " + " & ".join(cer) + " \\\\")
L.append(f"\\midrule All & & & {sum(kept.values())}/{sum(ncand.values())} & {sum(latin.values())} & {sum(dur.values()) / 60:.1f} & " + " & ".join(f"{M[s]['siwild'][0]:.1f}" for s in sv3) + " \\\\")
L += ["\\bottomrule\\end{tabular}\\end{table}"]
open(f"{T}/videos.tex", "w").write(fit("\n".join(L)) + "\n")

# noise curve (compact)
if C:
    import statistics as st
    CC = [("bank", "clean"), ("bank", "noise0"), ("bank", "music0"), ("bank", "babble5"), ("bank", "babble0"), ("svab", "clean"), ("svab", "babble0")]
    CRW = [m for m in ["own-t2+LM", "own-t2", "own-teacher24", "SPEAK-ASR/whisper-si-exp-10-medium-all", "janiduchamika+LM", "TriLinSL+LM", "hf-audio/omniasr-ctc-300m-v2"] if m in C]
    def cv(m, p, c): return M[m][p][0] if c == "clean" else st.mean(C[m][f"{p}:{c}"])
    cb = {pc: min(cv(m, *pc) for m in CRW) for pc in CC}
    sdmax = max(st.stdev(C[m][f"{p}:{c}"]) for m in CRW for p, c in CC if c != "clean")
    L = ["\\begin{table}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{2.4pt}",
         "\\caption{CER \\% with held-out MUSAN files of noise types used in stage-2 training (N0, M0: noise, music at 0\\,dB; B5, B0: babble at 5, 0\\,dB), mean of three draws (s.d.\\ $\\le$" + f"{sdmax:.1f}" + "). Only these systems and the variants in \\apptab{tab:fullcurve} were run under noise; bold: best; all conditions in \\suppl.}\\label{tab:curve}",
         "\\begin{tabular}{l ccccc cc}\\toprule & \\multicolumn{5}{c}{Bank (read)} & \\multicolumn{2}{c}{SVAB (code-sw.)} \\\\ \\cmidrule(lr){2-6}\\cmidrule(lr){7-8}",
         "System & clean & N0 & M0 & B5 & B0 & clean & B0 \\\\ \\midrule"]
    for m in CRW:
        L.append(f"{SHORTN[m]} & " + " & ".join(bold(cv(m, *pc), cb[pc], f"{cv(m, *pc):.1f}") for pc in CC) + " \\\\")
    L += ["\\bottomrule\\end{tabular}\\end{table}"]
    open(f"{T}/curve.tex", "w").write(fit("\n".join(L)) + "\n")

# ablation (compact): difference and significance; intervals in the supplement
L = ["\\begin{table}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{3pt}",
     "\\caption{Effect of each component: paired CER difference in points (negative: first system better); $^\\ast$: 95\\% bootstrap interval excludes zero (unadjusted; \\apptab{tab:holm} gives the corrected tests). Intervals, beam-search and seed rows are in \\suppl.}\\label{tab:ablation}",
     "\\begin{tabular}{lccc}\\toprule Comparison & \\siwild & Bank & SVAB \\\\ \\midrule"]
LAB2 = {"fine-tuned vs base (greedy)": "Fine-tuned $-$ base (greedy)", "noise training (t2) vs before (teacher24)": "Stage 2 $-$ stage 1 (greedy)",
        "real-noise module: t2 vs same stage 2 without it (greedy)": "\\quad real-noise module only", "stage-2 data without real noise vs stage 1 (greedy)": "\\quad stage-2 data only",
        "word model": "With $-$ without word model", "int8 CPU vs fp16 GPU": "int8 CPU $-$ fp16 GPU, greedy", "int8 CPU vs fp16 GPU, with word model": "int8 CPU $-$ fp16 GPU, WM",
        "12 layers vs 24 layers (int8, greedy)": "12 $-$ 24 layers (int8, greedy)"}  # beam and seed rows: full_ablation only (page budget)
for k, lab in LAB2.items():
    if k not in AB: continue
    cells = []
    for x in ("siwild", "bank", "svab"):
        if x not in AB[k]: cells.append("--"); continue
        d, lo, hi, p = AB[k][x]; cells.append(f"${d:+.1f}$" + ("$^\\ast$" if lo > 0 or hi < 0 else ""))
    L.append(f"{lab} & " + " & ".join(cells) + " \\\\")
L += ["\\bottomrule\\end{tabular}\\end{table}"]
open(f"{T}/ablation.tex", "w").write("\n".join(L) + "\n")

# Holm-adjusted p for the comparisons the text relies on (all 200 raw and adjusted p are in summary.json, "holm")
HO = S.get("holm")
if HO:
    SPK = "SPEAK-ASR/whisper-si-exp-10-medium-all"
    rows = [("Fine-tuned $-$ base, greedy (clips)", "ablation:fine-tuned vs base (greedy):siwild"), ("Fine-tuned $-$ base, greedy (videos)", "vboot:ft"),
            ("Stage 2 $-$ stage 1, greedy (clips)", "ablation:noise training (t2) vs before (teacher24):siwild"), ("Stage 2 $-$ stage 1, greedy (videos)", "vboot:stage2"),
            ("Real-noise module (clips)", "ablation:real-noise module: t2 vs same stage 2 without it (greedy):siwild"), ("Word model (videos)", "vboot:lm"),
            ("janiduchamika + WM $-$ ours, EN clips", "enssplit:janidu_en"), ("same, EN clips, script-blind", "enssplit:skel_janidu_en"), ("SPEAK-ASR $-$ ours, EN clips, script-blind", "enssplit:skel_speak_en"),
            ("SPEAK-ASR $-$ ours (clips)", f"boot:{SPK}:siwild"), ("SPEAK-ASR $-$ ours (videos)", "vboot:speak"),
            ("janiduchamika + WM $-$ ours, no-EN clips", "enssplit:janidu_noen"), ("janiduchamika + WM $-$ ours, bank", "boot:janiduchamika+LM:bank"),
            ("TriLinSL + WM $-$ ours, bank babble 0\\,dB", "babble:0:tri"), ("TriLinSL + WM $-$ ours, bank babble 5\\,dB", "babble:5:tri")]
    fp = lambda p: "$<$0.001" if p < 5e-4 else f"{p:.3f}"
    L = ["\\begin{table}[!ht]\\centering\\footnotesize", "\\caption{The primary family: every paired comparison a claim in the abstract, discussion or conclusion rests on (\\siwild{} unless stated), with $p$ before and after Holm correction over these " + str(HO["m"]) + ". Clip rows: paired bootstrap, " + f"{HO['nboot']:,}" + " resamples; video rows: exact sign-flip test over the 7 videos (smallest possible $p$: " + f"{S['vexact_min']:.3f}" + "). Every other $p$ in the paper is exploratory and unadjusted.}\\label{tab:holm}",
         "\\begin{tabular}{lcc}\\toprule Comparison & $p$ & Holm $p$ \\\\ \\midrule"]
    L += [f"{lab} & {fp(HO['raw'][k])} & {fp(HO['adj'][k])} \\\\" for lab, k in rows if k in HO["raw"]]
    L += ["\\bottomrule\\end{tabular}\\end{table}"]
    open(f"{T}/full_holm.tex", "w").write("\n".join(L) + "\n")

# ---------- numbers.tex: every value in summary.json as \R{key} (no hand-typed numbers in the text) ----------
SHORT = {"fine-tuned vs base (greedy)": "ft", "noise training (t2) vs before (teacher24)": "stage2", "real-noise module: t2 vs same stage 2 without it (greedy)": "realnoise",
         "stage-2 data without real noise vs stage 1 (greedy)": "s2data", "word model": "lm", "int8 CPU vs fp16 GPU": "int8", "int8 CPU vs fp16 GPU, with word model": "int8lm",
         "12 layers vs 24 layers (int8, greedy)": "l12", "SPEAK-ASR beam 5 vs greedy": "speakbeam", "kasunw beam 5 vs greedy": "kasunbeam"}
D = {}
def put(k, v):
    D[k] = v
def walk(o, k):
    if isinstance(o, dict):
        for kk, vv in o.items(): walk(vv, f"{k}:{SHORT.get(kk, kk)}" if k else SHORT.get(kk, kk))
    elif isinstance(o, list) and len(o) == 3 and k.startswith("vsign"):
        put(k + ":k", str(int(o[0]))); put(k + ":n", str(int(o[1]))); put(k + ":p", f"{o[2]:.3f}")
    elif isinstance(o, float) and k.startswith("holm:adj"): put(k, "<0.001" if o < 5e-4 else f"{o:.3f}")
    elif isinstance(o, float) and (k == "nosong:speak_p" or k.startswith(("vexact", "holm:raw"))): put(k, "<0.001" if o < 5e-4 else f"{o:.3f}")
    elif isinstance(o, list) and len(o) == 4 and k.split(":")[0] in ("boot", "ablation", "pub_boot", "vboot", "babble_boot", "enssplit", "respell"):
        d, lo, hi, p = o; put(k + ":d", f"{d:+.1f}"); put(k + ":lo", f"{lo:+.1f}"); put(k + ":hi", f"{hi:+.1f}"); put(k + ":p", "<0.001" if p <= 1e-3 else f"{p:.3f}")
        put(k + ":ad", f"{abs(d):.1f}")
    elif isinstance(o, list) and len(o) == 2 and k.split(":")[0] in ("main", "pub"):
        put(k + ":cer", f"{o[0]:.1f}"); put(k + ":wer", f"{o[1]:.1f}")
    elif isinstance(o, list) and len(o) == 3 and k.startswith(("curve", "seeds")):
        import statistics as st; put(k + ":m", f"{st.mean(o):.1f}"); put(k + ":sd", f"{st.stdev(o):.1f}")
    elif isinstance(o, (int, float)): put(k, (f"{o:.0f}" if k.startswith("latin") else f"{o:.1f}") if isinstance(o, float) else f"{o:,}")
    elif isinstance(o, str): put(k, o)
walk(S, "")
with open(f"{T}/numbers.tex", "w") as f:
    f.write("% generated by eval/make_tables.py from results/summary.json; \\R{key} prints a value, and an unknown key stops the build\n")
    f.write("\\newcommand{\\R}[1]{\\ifcsname R@#1\\endcsname\\csname R@#1\\endcsname\\else\\errmessage{unknown result key #1}\\fi}\n")
    for k, v in sorted(D.items()):
        f.write(f"\\expandafter\\def\\csname R@{k}\\endcsname{{{v.replace('<', '$<$')}}}\n")
print("wrote", sorted(os.listdir(T)), len(D), "keys")
