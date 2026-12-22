"""handler.py: AWS Lambda entry for Sinhala speech to text, running the released transcribe.py unchanged.
Event {"wav": base64 16-bit mono WAV at 16 kHz, "lm": true/false}; returns the text and timings.
The image decides the network, as transcribe.py does: latest/ present = 24 layers, absent = 12 layers."""
import os, sys, time, io, wave, base64, json, types
T0 = time.perf_counter()
import numpy as np
sys.modules["librosa"] = types.SimpleNamespace(load=lambda a, sr=16000: (a, sr))   # transcribe() gets decoded audio, so librosa is not shipped
import transcribe as T
WORDS, LAYERS = T.WORDS, 24 if os.path.isdir(T.LATEST) else 12
T.transcribe(1e-3 * np.random.default_rng(0).standard_normal(16000).astype("f4"))   # warm up during init, not in the first request
INIT_MS = (time.perf_counter() - T0) * 1000
COLD = True

def handler(event, context):
    global COLD
    if isinstance(event.get("body"), str): event = json.loads(event["body"])
    w = wave.open(io.BytesIO(base64.b64decode(event["wav"])))
    assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (16000, 1, 2), "send 16 kHz mono 16-bit WAV"
    a = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype("f4") / 32768
    T.WORDS = WORDS if event.get("lm", True) else None
    t = time.perf_counter(); text = T.transcribe(a); ms = (time.perf_counter() - t) * 1000
    out = dict(text=text, audio_s=len(a) / 16000, asr_ms=ms, init_ms=INIT_MS, cold=COLD, layers=LAYERS, lm=T.WORDS is not None, cpus=os.cpu_count())
    COLD = False
    return out
