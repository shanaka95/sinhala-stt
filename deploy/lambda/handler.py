"""handler.py: AWS Lambda entry for Sinhala speech to text, running the released transcribe.py unchanged.
Event {"wav": base64 16-bit mono WAV at 16 kHz, "lm": true/false}; returns the text and timings.
The image decides the network, as transcribe.py does: latest/ present = 24 layers, absent = 12 layers.
Models load in a background thread started during init: Lambda stops an init phase at 10 s and repeats it inside the first request,
and loading takes longer than that on a cold environment, so init returns at once and the first request waits for the thread instead."""
import os, sys, time, io, wave, base64, json, types, threading
T0 = time.perf_counter()
import numpy as np
sys.modules["librosa"] = types.SimpleNamespace(load=lambda a, sr=16000: (a, sr))   # transcribe() gets decoded audio, so librosa is not shipped
STATE, READY = {}, threading.Event()
import onnxruntime as ort
_Session = ort.InferenceSession
def _session(path, sess_options=None, providers=None, **kw):
    # ORT_THREADS / ORT_SPIN=0 (environment): Lambda shows more cores than its CPU quota below 10 GB (1 vCPU per 1,769 MB), and ONNX Runtime's default
    # of one busy-waiting thread per core can then stall on the quota; unset keeps ONNX Runtime's defaults, as in the released transcribe.py.
    o = sess_options or ort.SessionOptions()
    if int(os.environ.get("ORT_THREADS", "0")): o.intra_op_num_threads = int(os.environ["ORT_THREADS"])
    if os.environ.get("ORT_SPIN") == "0": o.add_session_config_entry("session.intra_op.allow_spinning", "0")
    return _Session(path, sess_options=o, providers=providers, **kw)
ort.InferenceSession = _session

def load():
    t = time.perf_counter(); import transcribe as T; STATE["load_ms"] = (time.perf_counter() - t) * 1000          # ONNX session + word model, at import
    t = time.perf_counter(); T.transcribe(1e-3 * np.random.default_rng(0).standard_normal(16000).astype("f4")); STATE["warmup_ms"] = (time.perf_counter() - t) * 1000
    STATE.update(T=T, words=T.WORDS, layers=24 if os.path.isdir(T.LATEST) else 12, threads=T.OURS[0].get_session_options().intra_op_num_threads, spin=os.environ.get("ORT_SPIN", "1"), init_ms=(time.perf_counter() - T0) * 1000)
    READY.set()
threading.Thread(target=load, daemon=True).start()
COLD = True

def handler(event, context):
    global COLD
    if isinstance(event.get("body"), str): event = json.loads(event["body"])
    w = wave.open(io.BytesIO(base64.b64decode(event["wav"])))
    assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (16000, 1, 2), "send 16 kHz mono 16-bit WAV"
    a = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype("f4") / 32768
    t = time.perf_counter(); READY.wait(); wait_ms = (time.perf_counter() - t) * 1000
    T = STATE["T"]; T.WORDS = STATE["words"] if event.get("lm", True) else None
    t = time.perf_counter(); text = T.transcribe(a); ms = (time.perf_counter() - t) * 1000
    out = dict(text=text, audio_s=len(a) / 16000, asr_ms=ms, wait_ms=wait_ms, cold=COLD, lm=T.WORDS is not None, cpus=os.cpu_count(),
               **{k: v for k, v in STATE.items() if k not in ("T", "words")})
    COLD = False
    return out
