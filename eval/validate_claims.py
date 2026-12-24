"""validate_claims.py: re-derive the paper's numbers from raw records, without analyze.py, lsumm.py or make_tables.py, and compare.
V1 server run logs vs the result files they wrote; V2 SiWild/bank/SVAB CER re-scored with a separate edit-distance implementation;
V3 Lambda RTF and cost from raw lambda.jsonl using *billed* ms; V4 GPU speed from raw per-clip timings; V5 training data hours and steps
from the training logs; V6 hardware named in the raw records. Prints one line per check and a FAIL count; writes results/validation.json."""
import time as _t
OUTV = "results/validation.json" if not __import__("os").path.exists("results/validation.json") else _t.strftime("results/validation.%Y-%m-%d-%H%M.json")   # never overwrite an earlier run
import json, os, re, glob, collections, statistics as st
from norm import norm
H = os.path.dirname(os.path.abspath(__file__)); X = f"{H}/../experiments"; os.chdir(H)
out, fails = collections.defaultdict(list), []
def chk(group, name, got, want, tol):
    ok = got is not None and want is not None and abs(got - want) <= tol
    out[group].append(dict(check=name, got=got, paper=want, ok=ok)); (None if ok else fails.append(f"{group}: {name}: got {got} vs {want}"))
    print(f"{'ok  ' if ok else 'FAIL'} {group:8s} {name}: {got} vs {want}")
def lev(a, b):   # plain dynamic programme, independent of rapidfuzz
    p = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        c = [i]
        for j, cb in enumerate(b, 1): c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (ca != cb)))
        p = c
    return p[-1]
assert lev("kitten", "sitting") == 3 and lev(["a", "b"], ["b"]) == 1
jl = lambda p: [json.loads(l) for l in open(p, encoding="utf8")]

# V1: every "## system" / "   set {...}" block in the server run logs must match the result file entry
for log in sorted(glob.glob(f"{X}/server_c/run_*.log") + glob.glob(f"{X}/server_c/seeds/*.log")):
    blocks, cur = [], None
    for line in open(log, encoding="utf8", errors="ignore"):
        m = re.match(r"## (\S+) ", line)
        if m: cur = m.group(1); continue
        m = re.match(r"\s+(\w+) (\{.*'cer'.*\})", line)
        if m and cur: blocks.append((cur, m.group(1), eval(m.group(2))["cer"]))
    res = {}
    for f in glob.glob(f"{X}/server_c/results_*.json"):
        for k, v in json.load(open(f)).items():
            for s, d in (v.get("sets") or {}).items(): res.setdefault((k, s), set()).add(d["cer"])
    for name, s, c in blocks:
        chk("V1", f"{os.path.basename(log)} {name} {s}", c if c in res.get((name, s), ()) else None, c, 0)

# V2: independent re-score against second-pass SiWild references for the systems the paper's main table reports
REF, SET, ORD = {}, {}, collections.defaultdict(list)
for r in jl("indep_manifest.jsonl") + jl("ytnoisy/manifest.jsonl"):
    k = os.path.splitext(os.path.basename(r["path"]))[0]; REF[k], SET[k] = r["text"], r["set"]; ORD[r["set"]].append(k)
for k, v in json.load(open("ytnoisy/adjudicated.json", encoding="utf8")).items():
    if v["status"] == "unusable": ORD["siwild"].remove(k)
    else: REF[k] = v["text"]
S = json.load(open("results/summary.json"))
SRC = {"results/results_siwild.json": None, "results/results_indep.json": None, "results/results_lm_siwild.json": "ytnoisy/manifest.jsonl", "results/results_lm_indep.json": "indep_manifest.jsonl"}
hyp = collections.defaultdict(dict)
for f, man in SRC.items():
    for name, v in json.load(open(f, encoding="utf8")).items():
        hy = v.get("hyps") or []
        pairs = [(os.path.splitext(a)[0], t) for a, t in hy] if hy and isinstance(hy[0], list) else list(zip([os.path.splitext(os.path.basename(r["path"]))[0] for r in jl(man)], hy))
        for k, t in pairs: hyp[name][k] = t
for name in hyp:
    if name not in S["main"]: continue
    for s in ("siwild", "bank", "svab"):
        ks = [k for k in ORD[s] if k in hyp[name]]
        if len(ks) != len(ORD[s]): continue
        e = sum(lev(norm(REF[k]), norm(hyp[name][k])) for k in ks); n = sum(len(norm(REF[k])) for k in ks)
        chk("V2", f"{name} {s} CER", round(100 * e / n, 2), round(S["main"][name][s][0], 2), 0.01)

# V8 (2026-12-24 panel review): SiWild split by English words, and the per-video sign test, re-derived with lev()
def cer_on(name, ks): return round(100 * sum(lev(norm(REF[k]), norm(hyp[name][k])) for k in ks) / sum(len(norm(REF[k])) for k in ks), 2)
EN = [k for k in ORD["siwild"] if re.search("[a-z]", norm(REF[k]))]; NOEN = [k for k in ORD["siwild"] if k not in EN]
chk("V8", "SiWild clips with English", len(EN), int(S["enssplit"]["n_en"]), 0)
for name in ("own-t2+LM", "janiduchamika+LM", "own-t2", "hf-audio/omniasr-ctc-300m-v2", "hf-audio/omniasr-ctc-1b-v2"):
    if name in hyp and all(k in hyp[name] for k in ORD["siwild"]):
        for part, ks in (("noen", NOEN), ("en", EN)): chk("V8", f"{name} SiWild {part} CER", cer_on(name, ks), round(S["enssplit"]["cer"][name][part], 2), 0.01)
from math import comb
SPK = "SPEAK-ASR/whisper-si-exp-10-medium-all"
if SPK in hyp:
    vids = sorted({k[:11] for k in ORD["siwild"]}); d = [cer_on(SPK, [k for k in ORD["siwild"] if k[:11] == v]) - cer_on("own-t2+LM", [k for k in ORD["siwild"] if k[:11] == v]) for v in vids]
    w, n = sum(x < 0 for x in d), sum(x != 0 for x in d)
    chk("V8", "SPEAK-ASR better in videos", w, S["vsign"]["speak"][0], 0)
    chk("V8", "sign-test p", round(min(1, 2 * sum(comb(n, i) for i in range(min(w, n - w) + 1)) / 2 ** n), 3), round(S["vsign"]["speak"][2], 3), 0.001)

# V3: Lambda from raw records: warm requests (not the first after a configuration change), RTF from billed ms, cost from the price list
L = jl("results/speed/lambda.jsonl"); LS = json.load(open("results/speed/lambda_summary.json"))
G = collections.defaultdict(list)
for r in L:
    if r["kind"] == "warm" and not r["cold"]: G[(r["function"], r["memory_mb"], r["lm"], r.get("threads") or 0, r.get("spin") or "1")].append(r)
for (f, m, lm, th, sp), v in G.items():
    key = f"{f}|{m}|warm|{lm}" + ("" if (th, sp) == (0, "1") else f"|t{th}s{sp}")
    if key not in LS: continue
    billed = sum(r["billed_ms"] for r in v) / 1000; audio = sum(r["audio_s"] for r in v)
    price = 0.0000166667 if "x86" in f else 0.0000133334
    cost = billed / audio * 3600 * m / 1024 * price + 360 * 0.2e-6
    chk("V3", f"{key} RTF (billed)", round(billed / audio, 3), round(LS[key]["rtf"], 3), 0.002)
    chk("V3", f"{key} $/audio-h (billed)", round(cost, 3), round(LS[key]["cost_per_audio_h"], 3), 0.001)

# V4: GPU speed: RTF = summed per-clip time / audio, mean over the three repeats
reps = [json.load(open(f)) for f in sorted(glob.glob("results/speed/speed_rep*.json"))]
for name in reps[0]:
    r = [sum(d[name]["t"]) / d[name]["audio_s"] for d in reps if name in d]
    out["V4"].append(dict(check=f"{name} GPU RTF", got=round(st.mean(r), 4), sd=round(st.stdev(r), 4) if len(r) > 1 else None, gpu=reps[0][name].get("gpu"), ok=True))
    print(f"info V4       {name}: GPU RTF {st.mean(r):.4f} over {len(r)} repeats on {reps[0][name].get('gpu')}")

# V5: training data hours, steps and best checkpoint from the raw training logs
def train_info(p):
    s = open(p, encoding="utf8", errors="ignore").read(); h = eval(re.search(r"train h (\{[^}]*\})", s).group(1))
    steps = [int(x) for x in re.findall(r"step (\d+) loss", s)]; secs = sum(float(x) * 100 for x in re.findall(r"([\d.]+)s/step", s))
    return h, max(steps), secs / 3600, s
h1, *_ = train_info(f"{X}/server_a/t24.log"); chk("V5", "stage-1 hours (sum of sources)", round(sum(h1.values()), 1), 204.0, 0.5)
h2, last, hrs, s2 = train_info(f"{X}/server_b/t2.log"); chk("V5", "stage-2 hours (sum of sources)", round(sum(h2.values()), 1), 144.0, 0.5)
chk("V5", "stage-2 updates", last, 20000, 0)
for k, want in dict(slr=80.0, parl=33.2, pod=3.4, yodas=0.1).items(): chk("V5", f"stage-2 {k} hours", h2.get(k), want, 0.05)
for k, want in dict(slr=176.9, yt=7.2, omni=7.4, cs=1.2, biz=1.6, en=10.1).items(): chk("V5", f"stage-1 {k} hours", h1.get(k), want, 0.05)
bl = re.findall(r"(?i)best[^\n]{0,60}", s2)[-2:]; print(f"info V5       stage-2 training time from step timings: {hrs:.1f} h; best-checkpoint lines: {bl}")
for n in ("seed1", "seed2", "nonoise"): print(f"info V5       {n}: {train_info(f'{X}/server_c/seeds/{n}.log')[2]:.1f} h")

# V6: hardware named in raw records
print("info V6       GPU (speed files):", {d[n].get("gpu") for d in reps for n in d})
print("info V6       server c env:", open("results/speed/speed_env.txt").read().strip().replace("\n", " | "))
print("info V6       Lambda vCPUs seen per memory:", sorted({(r["memory_mb"], r["cpus"]) for r in L}))
json.dump(dict(out, fails=fails), open(OUTV, "w"), indent=1, ensure_ascii=False)
print(f"\n{sum(len(v) for v in out.values())} checks, {len(fails)} FAIL")

# V7: numbers typed into the text (not generated): SiWild statistics, contamination counts, model sizes, best checkpoint
V = json.load(open("ytnoisy/verified.json", encoding="utf8")); C = {r["id"]: r for r in jl("ytnoisy/candidates.jsonl")}
ADJ = json.load(open("ytnoisy/adjudicated.json", encoding="utf8"))
kept = [k for k, v in V.items() if v["status"] != "unusable"]; fin = {k: (ADJ[k]["text"] if k in ADJ else V[k]["text"]) for k in kept}
chk("V7", "SiWild candidates", len(V), 130, 0); chk("V7", "SiWild kept", len(kept), 82, 0)
cnt = collections.Counter(v["status"] for v in V.values()); print("info V7       pass-1 statuses:", dict(cnt), "| rejection reasons:", collections.Counter(v["reason"].split(":")[0].strip().lower()[:20] for v in V.values() if v["status"] == "unusable").most_common(4))
chk("V7", "pass-1 accepted", cnt.get("correct"), 3, 0); chk("V7", "pass-1 corrected", cnt.get("fixed"), 79, 0); chk("V7", "pass-1 rejected", cnt.get("unusable"), 48, 0)
d = [C[k]["dur"] for k in kept]; chk("V7", "clip min s", round(min(d), 1), 5.4, 0.05); chk("V7", "clip max s", round(max(d), 1), 15.4, 0.05); chk("V7", "clip mean s", round(st.mean(d), 1), 10.4, 0.05)
chk("V7", "SiWild minutes", round(sum(d) / 60, 1), 14.2, 0.05); chk("V7", "SiWild videos", len({C[k]["video"] for k in kept}), 7, 0)
w = [norm(t).split() for t in fin.values()]; lat = [[x for x in ws if re.search("[a-z]", x)] for ws in w]
SS = S["siwild_stats"]; chk("V7", "SiWild words (pass 2)", sum(map(len, w)), int(SS["words"].replace(",", "")), 0); chk("V7", "clips with English", sum(bool(x) for x in lat), int(SS["en_clips"]), 0); chk("V7", "English tokens", sum(map(len, lat)), int(SS["en_tokens"]), 0)
cc = collections.Counter("CC BY" if "Creative Commons" in C[k]["license"] else "standard" for k in kept); chk("V7", "CC BY clips (audio released)", cc["CC BY"], 65, 0); chk("V7", "standard-licence clips", cc["standard"], 17, 0)
P = json.load(open("checks/contam_public.json")); chk("V7", "YouTube test clips from shared videos", P["yt_test_vs_train"]["test_rows_from_shared_videos"], 400, 0); chk("V7", "YouTube test clips", P["yt_test_vs_train"]["test_rows"], 405, 0)
chk("V7", "SA-B utterances", P["sabench_vs_speakasr_openslr_train"]["bench_rows"], 9292, 0); chk("V7", "SA-B in SPEAK-ASR train split", json.load(open("checks/contam_sabench_ids.json"))["train"], 7473, 0)
LO = json.load(open("checks/lm_overlap.json"))["out"]["sabench"]; chk("V7", "SA-B exact lines in LM corpus", LO["exact_line_in_corpus"], 283, 0); chk("V7", "SA-B sharing a 5-gram", LO["shares_5gram"], 1308, 0)
ch = json.load(open("../latest/chars.json")); chk("V7", "output symbols", len(ch), 118, 0)
chk("V7", "Sinhala letters/signs in U+0D82-U+0DF3", sum(0x0D82 <= ord(c[0]) <= 0x0DF3 for c in ch if len(c) == 1), 79, 0)
s12 = float(re.search(r"params M ([\d.]+)", open(f"{X}/server_a/more.log").read()).group(1)); chk("V7", "12-layer params M (training log)", s12, 164.4, 0.05)
chk("V7", "24-layer params M", json.load(open("results/results_siwild.json"))["own-t2"]["params_M"], 315.6, 0.05)
bs = re.search(r"EVAL (\d+) (\S+) .*\n(?:.*\n)*?TRAINDONE best \2", s2); chk("V7", "stage-2 best checkpoint step", int(bs.group(1)) if bs else None, 19000, 0)
json.dump(dict(out, fails=fails), open(OUTV, "w"), indent=1, ensure_ascii=False)
print(f"\nwith V7: {sum(len(v) for v in out.values())} checks, {len(fails)} FAIL")
