"""whisper_tokens.py: how many Whisper tokens the SiWild references need (per second of audio, per Sinhala and per English word), which bounds the
autoregressive decoding steps of every Whisper fine-tune (all share Whisper's byte-level BPE). Output: results/speed/whisper_tokens.json.
Run from eval/ (needs cpu_models/speak_merged from prep_cpu_variants.py, or any Whisper tokenizer folder as argv[1])."""
import json, re, sys
from transformers import AutoTokenizer
t = AutoTokenizer.from_pretrained(sys.argv[1] if len(sys.argv) > 1 else "cpu_models/speak_merged")
n = lambda s: len(t(s, add_special_tokens=False)["input_ids"])
M = [json.loads(l) for l in open("ytnoisy/manifest.jsonl", encoding="utf8")]
A = json.load(open("ytnoisy/adjudicated.json", encoding="utf8"))   # second-pass references, as scored everywhere else
M = [dict(m, text=A[k]["text"]) if (k := m["path"].rsplit("/", 1)[-1][:-4]) in A else m for m in M if A.get(m["path"].rsplit("/", 1)[-1][:-4], {}).get("status") != "unusable"]
sec = sum(m["dur"] for m in M); tok = sum(n(m["text"]) for m in M)
si = [w for m in M for w in m["text"].split() if re.search("[\u0d80-\u0dff]", w)]; en = [w for m in M for w in m["text"].split() if re.fullmatch("[A-Za-z']+", w)]
per = lambda W: sum(n(" " + w) for w in W) / len(W)
out = dict(tokens=tok, audio_s=round(sec, 1), tokens_per_s=round(tok / sec, 1), seconds_to_448=round(448 / (tok / sec)), max_clip_tokens=max(n(m["text"]) for m in M),
           tokens_per_sinhala_word=round(per(si), 1), sinhala_words=len(si), tokens_per_english_word=round(per(en), 1), english_words=len(en))
json.dump(out, open("results/speed/whisper_tokens.json", "w"), indent=1); print(out)
