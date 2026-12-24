"""speed_cpu_others.py OUT.json NAME KIND MODEL [PROCESSOR]: CPU timing of one system on the 82 SiWild clips, on an otherwise idle machine.
KIND: ours_torch (our weights in PyTorch fp32, greedy), torch_ctc (AutoModelForCTC, fp32), omni_ctc (omniASR CTC, fp32), whisper / whisper_lora (Transformers fp32, greedy, language si),
ct2 (faster-whisper / CTranslate2 int8, greedy, language si; MODEL is a converted folder), onnx_ctc (ONNX Runtime int8 of an HF CTC model; MODEL is a folder
with model.int8.onnx + the HF processor). Same decoding as the GPU runs (bench.py). One warm-up clip, then each clip is timed with the audio already decoded.
Saves per-clip times and texts, so the CER can be checked against the GPU run; appends to OUT.json under NAME."""
import sys, os, json, time, platform, subprocess
import numpy as np, librosa, torch
out, name, kind, mid = sys.argv[1:5]; proc = sys.argv[5] if len(sys.argv) > 5 else None
torch.set_num_threads(os.cpu_count())
rows = [json.loads(l) for l in open("ytnoisy/manifest.jsonl", encoding="utf8")]
audio = [librosa.load("ytnoisy/clips/" + os.path.basename(r["path"]), sr=16000)[0] for r in rows]
if kind in ("torch_ctc", "omni_ctc", "onnx_ctc"):
    from transformers import AutoProcessor, AutoModelForCTC
    pr = AutoProcessor.from_pretrained(proc or mid)
    if kind == "onnx_ctc":
        import onnxruntime as ort; S = ort.InferenceSession(os.path.join(mid, "model.int8.onnx"), providers=["CPUExecutionProvider"]); n_par = None
        def asr(a): return pr.batch_decode(S.run(None, {"input_values": pr(a, sampling_rate=16000, return_tensors="np").input_values.astype("f4")})[0].argmax(-1))[0]
    else:
        m = AutoModelForCTC.from_pretrained(mid, dtype=torch.float32).eval(); n_par = sum(p.numel() for p in m.parameters())
        def asr(a):
            x = pr(a, sampling_rate=16000, return_tensors="pt")
            return pr.decode(m.generate(**x), skip_special_tokens=True)[0] if kind == "omni_ctc" else pr.batch_decode(m(**x).logits.argmax(-1))[0]
elif kind == "ours_torch":   # our fine-tuned weights (MODEL folder: model.safetensors, config.json, chars.json) in PyTorch fp32, greedy, our character list
    from transformers import AutoProcessor, AutoModelForCTC
    sys.path.insert(0, ".."); from transcribe import one_script
    pr = AutoProcessor.from_pretrained(proc); m = AutoModelForCTC.from_pretrained(mid, dtype=torch.float32).eval(); n_par = sum(p.numel() for p in m.parameters())
    ch = json.load(open(os.path.join(mid, "chars.json"), encoding="utf8")); ch = ["", ""] + ch[2:] if isinstance(ch, list) else ch["chars"]
    def asr(a):
        ids = m(**pr(a, sampling_rate=16000, return_tensors="pt")).logits[0].argmax(-1).tolist()
        return " ".join(map(one_script, "".join(ch[i] for k, i in enumerate(ids) if i != 0 and (k == 0 or i != ids[k - 1])).split()))
elif kind in ("whisper", "whisper_lora"):
    from transformers import WhisperForConditionalGeneration as W, WhisperProcessor as WP, GenerationConfig
    try: pr = WP.from_pretrained(mid)
    except Exception: pr = WP.from_pretrained(proc)
    m = W.from_pretrained("openai/whisper-medium" if kind == "whisper_lora" else mid, dtype=torch.float32)
    if kind == "whisper_lora":
        from peft import PeftModel; m = PeftModel.from_pretrained(m, mid).merge_and_unload()
    m = m.eval(); g = m.generation_config; g.forced_decoder_ids = None; g.suppress_tokens = None; n_par = sum(p.numel() for p in m.parameters())
    if not getattr(g, "lang_to_id", None): m.generation_config = GenerationConfig.from_pretrained("openai/whisper-large-v3" if m.config.vocab_size == 51866 else "openai/whisper-small")
    def asr(a):
        x = pr.feature_extractor(a, sampling_rate=16000, return_tensors="pt").input_features
        return pr.tokenizer.decode(m.generate(x, max_length=None, language="si", task="transcribe", num_beams=1)[0], skip_special_tokens=True)
elif kind == "ct2":
    from faster_whisper import WhisperModel
    m = WhisperModel(mid, device="cpu", compute_type="int8", cpu_threads=os.cpu_count()); n_par = None
    m.max_length = 896   # CTranslate2 4.9.4 stops Whisper decoding at half of max_length (448 -> 224 tokens, cutting long Sinhala outputs); 896 gives the full 448
    RETRY = []
    def asr(a):
        try: return " ".join(s.text for s in m.transcribe(a, language="si", task="transcribe", beam_size=1, vad_filter=False, condition_on_previous_text=False, without_timestamps=True, temperature=0.0, compression_ratio_threshold=None, log_prob_threshold=None, no_speech_threshold=None)[0]).strip()
        except RuntimeError:   # a runaway output reached the 448 decoder positions: decode this clip again with the stock limit (as GPU max_new_tokens=440 would cut it)
            RETRY.append(len(H)); m.max_length = 448
            try: return " ".join(s.text for s in m.transcribe(a, language="si", task="transcribe", beam_size=1, vad_filter=False, condition_on_previous_text=False, without_timestamps=True, temperature=0.0, compression_ratio_threshold=None, log_prob_threshold=None, no_speech_threshold=None)[0]).strip()
            finally: m.max_length = 896
else: raise SystemExit(f"unknown kind {kind}")
with torch.inference_mode():
    T, H = [], []; asr(np.random.default_rng(0).standard_normal(16000 * 5).astype("f4") * .01)
    if kind == "ct2": RETRY.clear()   # only count retries on the test clips
    for a in audio:
        t = time.perf_counter(); H.append(asr(a)); T.append(time.perf_counter() - t)
secs = sum(len(a) for a in audio) / 16000
res = json.load(open(out)) if os.path.exists(out) else {}
res[name] = dict(retried_clips=locals().get("RETRY", []), fixed_decoding=True, kind=kind, model=mid, params=n_par, rtf=sum(T) / secs, med_s=float(np.median(T)), p90_s=float(np.percentile(T, 90)), t=[round(x, 3) for x in T], hyps=H,
                 machine=f"{platform.machine()} {subprocess.run(['sysctl', '-n', 'machdep.cpu.brand_string'], capture_output=True, text=True).stdout.strip()}, {os.cpu_count()} threads, torch {torch.__version__}")
json.dump(res, open(out, "w"), ensure_ascii=False)
print(name, f"RTF {res[name]['rtf']:.3f} median {res[name]['med_s']:.2f}s p90 {res[name]['p90_s']:.2f}s", flush=True)
