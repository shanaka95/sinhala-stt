"""build_release.py: SiWild release folder -> ../release/siwild/ (Hugging Face dataset layout).
audio/: the clips of Creative-Commons videos only (16 kHz mono WAV, cut exactly as scored). The standard-licence video gets IDs, times and transcripts, no audio.
siwild.jsonl: one row per candidate clip (130): times, source, licence, pass-1 status/text, pass-2 status/text (when ytnoisy/adjudicated.json exists), the machine draft.
Run from eval/:  python3 build_release.py"""
import json, os, shutil, collections, re, wave
import numpy as np
OUT = "../release/siwild"; os.makedirs(f"{OUT}/audio", exist_ok=True)
cand = [json.loads(l) for l in open("ytnoisy/candidates.jsonl", encoding="utf8")]
p1 = json.load(open("ytnoisy/verified.json", encoding="utf8")); drafts = json.load(open("ytnoisy/drafts.json", encoding="utf8"))
p2 = json.load(open("ytnoisy/adjudicated.json", encoding="utf8")) if os.path.exists("ytnoisy/adjudicated.json") else {}
GEN = {"-d9z76I6THI": "travel vlog", "1lDUfJzR1Fg": "tech vlog", "7-W6OEWwie0": "TV news", "CuM9s0HUQpI": "party vlog", "Jm2v8CZAuqQ": "career talk",
       "KQwXSUpf-JM": "travel vlog", "Y9wLKbgyP8A": "city walk", "kbQncWnWuQQ": "travel talk", "nLuGlJmsGS0": "personal vlog"}
def level_range_db(path):
    "95th minus 10th percentile of 30-ms frame levels: a rough sign of how far speech rises above the background (not a true SNR)"
    w = wave.open(path); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float); n = int(0.03 * w.getframerate())
    db = 10 * np.log10(np.mean(x[: len(x) // n * n].reshape(-1, n) ** 2, 1) + 1e-9); return round(float(np.percentile(db, 95) - np.percentile(db, 10)), 1)
info = {f[:-10]: json.load(open(f"raw/yt/{f}")) for f in os.listdir("raw/yt") if f.endswith(".info.json")}
rows, n = [], collections.Counter()
for c in cand:
    k, v = c["id"], c["video"]; cc = bool(info[v].get("license")); s1 = p1[k]["status"]
    usable = s1 != "unusable" and (not p2 or p2.get(k, {}).get("status") != "unusable")
    audio = None
    if cc and usable:
        audio = f"audio/{k}.wav"; shutil.copyfile(f"ytnoisy/clips/{k}.wav", f"{OUT}/{audio}")
    rows.append(dict(id=k, video_id=v, url=f"https://www.youtube.com/watch?v={v}&t={int(c['start'])}s", start_s=c["start"], end_s=c["end"], duration_s=c["dur"],
                     channel=info[v]["channel"].strip(), title=info[v]["title"], upload_date=info[v].get("upload_date"),
                     licence="CC BY (Creative Commons Attribution, as marked on YouTube)" if cc else "standard YouTube licence: audio not redistributed",
                     in_test_set=usable, audio_file=audio,   # not 'audio': the Hub viewer would load it as an audio column and fail on the clips without audio
                     genre=GEN.get(v), level_range_db=level_range_db(f"ytnoisy/clips/{k}.wav"), draft_speak_asr=drafts.get(k), pass1_status=s1, pass1_text=p1[k].get("text") if s1 != "unusable" else None,
                     pass1_reason=p1[k].get("reason") or None, pass2_status=p2.get(k, {}).get("status"), pass2_text=p2.get(k, {}).get("text"),
                     text=(p2.get(k, {}).get("text") or p1[k].get("text")) if usable else None))
    rows[-1]["has_english"] = bool(rows[-1]["text"] and re.search("[A-Za-z]", rows[-1]["text"]))
    rows[-1]["reference_pass"] = (2 if p2 else 1) if usable else None
    n["usable" if usable else "rejected"] += 1; n["audio"] += audio is not None
with open(f"{OUT}/siwild.jsonl", "w", encoding="utf8") as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
with open(f"{OUT}/audio/metadata.jsonl", "w", encoding="utf8") as f:   # Hugging Face audiofolder: playable clips with their reference
    for r in rows:
        if r["audio_file"]: f.write(json.dumps(dict(file_name=os.path.basename(r["audio_file"]), text=r["text"], id=r["id"], video_id=r["video_id"], channel=r["channel"], url=r["url"],
                                               genre=r["genre"], duration_s=r["duration_s"], has_english=r["has_english"], level_range_db=r["level_range_db"],
                                               reference_pass=r["reference_pass"]), ensure_ascii=False) + "\n")
os.makedirs(f"{OUT}/noise_curve", exist_ok=True)   # recipe for the held-out noise test: script + list of held-out noise files (audio not redistributed: MUSAN music tracks carry mixed licences)
for src in ("noise_curve/make_curve.py", "noise_curve/noise_test_split.json"): shutil.copyfile(src, f"{OUT}/{src}")
assert n["usable"] == sum(r["in_test_set"] for r in rows) and all(os.path.exists(f"{OUT}/{r['audio_file']}") for r in rows if r["audio_file"])
assert not any(r["audio_file"] for r in rows if r["licence"].startswith("standard"))
print(dict(n), "pass 2 present" if p2 else "pass 2 MISSING (pass-1 text only)")
