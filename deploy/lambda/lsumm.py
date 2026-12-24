"""lsumm.py [lambda.jsonl]: Lambda results per function and memory: warm server-side Duration (median / p90), RTF, client round trip and network share,
cold-start latency, burst, and compute cost per hour of audio (ap-south-1 on-demand prices, Dec 2026: Arm $0.0000133334, x86 $0.0000166667 per GB-s;
$0.20 per 1M requests). Also CER of the warm outputs, to show the deployed model is the evaluated one."""
import sys, os, json, collections, numpy as np
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../eval")
R = [json.loads(l) for l in open(sys.argv[1] if len(sys.argv) > 1 else f"{E}/results/speed/lambda.jsonl", encoding="utf8")]
sys.path.insert(0, E); from norm import norm          # the paper's scoring (analyze.py)
from rapidfuzz.distance import Levenshtein; ed = Levenshtein.distance
REF = {os.path.basename(json.loads(l)["path"]): json.loads(l)["text"] for l in open(f"{E}/ytnoisy/manifest.jsonl", encoding="utf8")}
ADJ = f"{E}/ytnoisy/adjudicated.json"   # second-pass references, as in every other SiWild score in the paper
if os.path.exists(ADJ): REF.update({k + ".wav": v["text"] for k, v in json.load(open(ADJ, encoding="utf8")).items() if v["status"] != "unusable"})
G = collections.defaultdict(list)
for r in R:
    if r["kind"] == "warm" and r["cold"]: r = dict(r, kind="cold-in-pass")   # first request after a configuration change: not a warm measurement
    G[(r["function"], r["memory_mb"], r["kind"], r["lm"], r.get("threads") or 0, r.get("spin") or "1")].append(r)   # threads 0 = ONNX Runtime default
q = lambda x: f"{np.median(x):6.0f} / {np.percentile(x, 90):6.0f}"
out = {}
for (f, m, k, lm, th, sp), v in sorted(G.items()):
    tag = "" if (th, sp) == (0, "1") else f"|t{th}s{sp}"
    price = 0.0000166667 if "x86" in f else 0.0000133334
    if k == "warm":
        rtf = sum(r["duration_ms"] for r in v) / 1000 / sum(r["audio_s"] for r in v)
        cost_h = rtf * 3600 * m / 1024 * price + 360 * 0.2 / 1e6       # one request per 10 s of audio
        P = collections.defaultdict(list)
        for i, r in enumerate(v): P[r.get("pass") or f"block{i // 82}"].append(r)   # older rows have no pass id: their passes are consecutive blocks of 82
        P = list(P.values())
        rtf_p = [sum(r["duration_ms"] for r in p) / 1000 / sum(r["audio_s"] for r in p) for p in P]
        cer = 100 * sum(ed(norm(REF[r["clip"]]), norm(r["text"])) for r in v) / sum(len(norm(REF[r["clip"]])) for r in v)
        out[f"{f}|{m}|warm|{lm}{tag}"] = dict(n=len(v), rtf_passes=rtf_p, rtf_sd=float(np.std(rtf_p, ddof=1)) if len(P) > 1 else None, cpus=v[0]["cpus"], dur_med=float(np.median([r["duration_ms"] for r in v])), dur_p90=float(np.percentile([r["duration_ms"] for r in v], 90)),
                                         rtf=rtf, rtt_med=float(np.median([r["rtt_ms"] for r in v])), net_med=float(np.median([r["rtt_ms"] - r["duration_ms"] for r in v])), cost_per_audio_h=cost_h, cer=cer,
                                         max_mem=max(r["max_mem_mb"] for r in v))
        print(f"{f + tag:26s} {m:5d} warm lm={lm!s:5} passes {' '.join(f'{x:.3f}' for x in rtf_p)} n={len(v)} cpus={v[0]['cpus']} dur {q([r['duration_ms'] for r in v])} RTF {rtf:.3f} | rtt {q([r['rtt_ms'] for r in v])} | ${cost_h:.3f}/audio-h | CER {cer:.2f} | mem {max(r['max_mem_mb'] for r in v)}")
    else:
        total = [r["rtt_ms"] for r in v]
        out[f"{f}|{m}|{k}{tag}"] = dict(n=len(v), rtt_med=float(np.median(total)), rtt_max=float(max(total)), dur_med=float(np.median([r["duration_ms"] for r in v])),
                                   wait_med=float(np.median([r.get("wait_ms") or 0 for r in v])), cold_envs=sum(r["cold"] for r in v))
        print(f"{f + tag:26s} {m:5d} {k:10s} n={len(v)} rtt {q(total)} max {max(total):6.0f} | duration {q([r['duration_ms'] for r in v])} | load wait {q([r.get('wait_ms') or 0 for r in v])} | cold envs {sum(r['cold'] for r in v)}")
json.dump(out, open(f"{E}/results/speed/lambda_summary.json", "w"), indent=1)
