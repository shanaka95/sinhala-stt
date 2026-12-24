# det_cpu.py: is our int8 CPU output the same from run to run? Transcribe the SiWild clips whose text differed between two earlier runs, 3 times each.
import sys, os, json
sys.path.insert(0, os.path.dirname(os.getcwd())); exec(open("eval_lm.py", encoding="utf8").read().split("\nrows = ")[0])
import transcribe as T
rows = [json.loads(l) for l in open("ytnoisy/manifest.jsonl", encoding="utf8")]
a = json.load(open("results/local_int8_siwild.json"))["ours-int8"]["hyps"]; b = json.load(open("results/segments.json"))["20s"]["hyps"][156:]
idx = [i for i in range(82) if a[i] != b[i]][:6]; T.WORDS = None
for i in idx:
    outs = [norm(T.transcribe(local(rows[i]["path"]))) for _ in range(3)]
    print(i, "same 3x" if len(set(outs)) == 1 else "VARIES", "| =run1" if outs[0] == a[i] else "", "| =run2" if outs[0] == b[i] else "", flush=True)
