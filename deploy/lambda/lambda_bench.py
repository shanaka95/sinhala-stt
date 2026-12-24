"""lambda_bench.py OUT.jsonl LAYERS MEMORY_MB COLD_N [BURST_N]: on Lambda sinhala-stt-LAYERS (ap-south-1, arm64), set memory, then
COLD_N cold starts (each forced by a configuration change, which retires running environments), then one warm pass over the 82 SiWild clips
with the word model and one without, then optionally BURST_N simultaneous requests right after a configuration change (scale-out from cold).
Env ORT_THREADS / ORT_SPIN are set on the function. Per call: client round trip from this machine, Lambda Duration / Init Duration / Max Memory (REPORT line), recognition time inside the handler, text."""
import sys, os, json, time, base64, re, uuid, subprocess, boto3, concurrent.futures as cf
from botocore.config import Config
out, layers, mem, cold_n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); burst = int(sys.argv[5]) if len(sys.argv) > 5 else 0
F = os.environ.get("FUNCTION", f"sinhala-stt-{layers}"); L = boto3.client("lambda", region_name="ap-south-1", config=Config(max_pool_connections=64, read_timeout=300))
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../eval")
rows = [json.loads(l) for l in open(f"{E}/ytnoisy/manifest.jsonl", encoding="utf8")]
WAV = {os.path.basename(r["path"]): base64.b64encode(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{E}/ytnoisy/clips/" + os.path.basename(r["path"]), "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", "-f", "wav", "-"],
                                                                     capture_output=True, check=True).stdout).decode() for r in rows}
ORT = {k: os.environ[k] for k in ("ORT_THREADS", "ORT_SPIN") if os.environ.get(k)}   # passed on to the function (handler.py); unset = ONNX Runtime defaults
def config():
    L.update_function_configuration(FunctionName=F, MemorySize=mem, Environment={"Variables": {"NONCE": uuid.uuid4().hex, **ORT}}); L.get_waiter("function_updated_v2").wait(FunctionName=F)
def call(clip, kind, lm=True):
    t = time.perf_counter(); r = L.invoke(FunctionName=F, Payload=json.dumps({"wav": WAV[clip], "lm": lm}).encode(), LogType="Tail"); rtt = (time.perf_counter() - t) * 1000
    b = json.loads(r["Payload"].read()); log = base64.b64decode(r["LogResult"]).decode()
    g = lambda k: (lambda m: float(m.group(1)) if m else None)(re.search(k + r": ([\d.]+) ms", log))
    assert "text" in b, (b, log[-600:])
    return dict(layers=int(layers), memory_mb=mem, kind=kind, clip=clip, lm=b["lm"], rtt_ms=round(rtt, 1), duration_ms=g("Duration"), billed_ms=g("Billed Duration"), init_ms=g("Init Duration"),
                max_mem_mb=(lambda m: int(m.group(1)) if m else None)(re.search(r"Max Memory Used: (\d+) MB", log)), cold=b["cold"], asr_ms=round(b["asr_ms"], 1),
                audio_s=round(b["audio_s"], 3), cpus=b["cpus"], handler_init_ms=round(b.get("init_ms") or 0, 1), text=b["text"], payload_kb=round(len(WAV[clip]) / 1024, 1), function=F,
                **{k: b.get(k) for k in ("wait_ms", "load_ms", "warmup_ms", "threads", "spin")})
NO_LM = False
f = open(out, "a"); clips = list(WAV); mid = sorted(clips, key=lambda c: len(WAV[c]))[len(clips) // 2]   # median-length clip for cold starts
for k in range(cold_n):
    config(); r = call(mid, "cold"); f.write(json.dumps(r, ensure_ascii=False) + "\n"); f.flush(); print("cold", r["rtt_ms"], r["init_ms"], r["duration_ms"], flush=True)
if cold_n == 0: config()   # otherwise the warm pass would run at the memory left by the previous run
for lm in ((True, False) if os.environ.get("WARM", "1") == "1" else ()):   # WARM=0: cold starts only
    if not lm and NO_LM: break   # the function has no word model (lm comes back False), so a second pass would repeat the first
    PASS = uuid.uuid4().hex[:8]   # pass id, for the spread between passes
    for c in clips:
        r = call(c, "warm", lm); r["pass"] = PASS; NO_LM = not r["lm"]; f.write(json.dumps(r, ensure_ascii=False) + "\n")
    f.flush()
if burst:
    config()
    for kind in ("burst-cold", "burst-warm"):
        with cf.ThreadPoolExecutor(burst) as ex: R = list(ex.map(lambda k: call(clips[k % len(clips)], kind), range(burst)))
        for r in R: f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(kind, "cold envs", sum(r["cold"] for r in R), "rtt max", max(r["rtt_ms"] for r in R), flush=True)
print("LAMBDADONE", layers, mem, flush=True)
