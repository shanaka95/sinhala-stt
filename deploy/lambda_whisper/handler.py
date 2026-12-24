"""handler.py: AWS Lambda entry for SPEAK-ASR Whisper-medium (LoRA merged) as CTranslate2 int8 via faster-whisper, greedy, language si: the baseline counterpart
of deploy/lambda/handler.py, with the same event and reply, so lambda_bench.py measures both alike. Event {"wav": base64 16-bit mono 16 kHz WAV}."""
import os, time, io, wave, base64, json, threading
T0 = time.perf_counter()
import numpy as np
STATE, READY = {}, threading.Event()
THREADS = int(os.environ.get("ORT_THREADS") or 0)   # same variable as deploy/lambda/handler.py, so lambda_bench.py pins both alike; 0 = one thread per visible core
def load():
    t = time.perf_counter(); from faster_whisper import WhisperModel
    m = WhisperModel(os.path.join(os.path.dirname(os.path.abspath(__file__)), "model"), device="cpu", compute_type="int8", cpu_threads=THREADS or os.cpu_count()); m.max_length = 896; STATE["load_ms"] = (time.perf_counter() - t) * 1000
    t = time.perf_counter(); list(m.transcribe(1e-3 * np.random.default_rng(0).standard_normal(16000 * 3).astype("f4"), language="si", beam_size=1, without_timestamps=True, temperature=0.0, max_new_tokens=4)[0]); STATE["warmup_ms"] = (time.perf_counter() - t) * 1000   # warm-up: a few tokens touch every kernel; decoding noise in full ran away for ~35 s
    STATE.update(m=m, init_ms=(time.perf_counter() - T0) * 1000, ct2_threads=THREADS or os.cpu_count(), threads=THREADS); READY.set()
def asr(m, a):   # m.max_length = 896: CTranslate2 4.9.4 stops Whisper decoding at half of max_length, which cut long Sinhala outputs at 224 tokens
    try: return " ".join(s.text for s in m.transcribe(a, language="si", task="transcribe", beam_size=1, vad_filter=False, condition_on_previous_text=False, without_timestamps=True, temperature=0.0, compression_ratio_threshold=None, log_prob_threshold=None, no_speech_threshold=None)[0]).strip()
    except RuntimeError:   # a runaway output reached Whisper's 448 positions: decode again with the stock limit
        m.max_length = 448
        try: return " ".join(s.text for s in m.transcribe(a, language="si", task="transcribe", beam_size=1, vad_filter=False, condition_on_previous_text=False, without_timestamps=True, temperature=0.0, compression_ratio_threshold=None, log_prob_threshold=None, no_speech_threshold=None)[0]).strip()
        finally: m.max_length = 896
threading.Thread(target=load, daemon=True).start()
COLD = True
def handler(event, context):
    global COLD
    if isinstance(event.get("body"), str): event = json.loads(event["body"])
    w = wave.open(io.BytesIO(base64.b64decode(event["wav"])))
    assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (16000, 1, 2), "send 16 kHz mono 16-bit WAV"
    a = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype("f4") / 32768
    t = time.perf_counter(); READY.wait(); wait_ms = (time.perf_counter() - t) * 1000
    t = time.perf_counter(); text = asr(STATE["m"], a); ms = (time.perf_counter() - t) * 1000
    out = dict(text=text, audio_s=len(a) / 16000, asr_ms=ms, wait_ms=wait_ms, cold=COLD, lm=False, cpus=os.cpu_count(), **{k: v for k, v in STATE.items() if k != "m"})
    COLD = False
    return out
