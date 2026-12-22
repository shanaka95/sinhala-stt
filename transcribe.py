"""Sinhala speech to text, on an ordinary computer (no GPU).

    pip install onnxruntime librosa gradio
    python transcribe.py recording.wav
    python transcribe.py --web          # microphone page on https://localhost:7861
"""
import json, os, re, subprocess, sys
import librosa, numpy as np, onnxruntime as ort

HERE = os.path.dirname(os.path.abspath(__file__))
def load(folder):
    """(model, letters, number of the "nothing" mark)"""
    with open(os.path.join(folder, "chars.json"), encoding="utf8") as f:
        chars = json.load(f)
    if isinstance(chars, list):        # ours: marks 0 and 1 are blank and unused
        chars = dict(blank=0, chars=["", ""] + chars[2:])
    return ort.InferenceSession(os.path.join(folder, "model.int8.onnx"), providers=["CPUExecutionProvider"]), chars["chars"], chars["blank"]


LATEST = os.path.join(HERE, "latest")          # 24-layer model, run t2 step 19,000 (2026-12-21)
OURS = load(LATEST if os.path.isdir(LATEST) else HERE)
LONGEST = 20 * 16000


def word_model(chars):
    """Beam search with the Sinhala word model (lm.bin), which fixes most misspelled words; None when lm.bin or the decoder is missing (then each moment's likeliest letter is read)."""
    if not os.path.exists(os.path.join(HERE, "lm.bin")):
        return None
    try:
        from pyctcdecode import build_ctcdecoder
    except ImportError:
        return None
    with open(os.path.join(HERE, "lm_words.txt"), encoding="utf8") as f:
        words = f.read().split()
    labels = [c or "\u2047" * (k > 0) for k, c in enumerate(chars)]      # blank is "", the unused mark must differ from it
    return build_ctcdecoder(labels, os.path.join(HERE, "lm.bin"), words, alpha=0.5, beta=0.5)   # weights tuned on held-out parliament + podcast clips


WORDS = word_model(OURS[1])
ORIGINAL = None                 # set by --web when the untouched Meta model is shown


def pieces(audio):
    """Cut long recordings at their quietest moments."""
    while len(audio) > LONGEST:
        window = audio[LONGEST // 2:LONGEST]
        loudness = np.convolve(window ** 2, np.ones(3200), "valid")[::160]
        cut = LONGEST // 2 + int(loudness.argmin()) * 160 + 1600
        yield audio[:cut]
        audio = audio[cut:]
    if len(audio) >= 4000:
        yield audio


CONSONANT = dict(zip("bcdfghjklmnpqrstvwxyz", "බකඩෆගහජකලමනපකරසටවවසයස"))
VOWEL = dict(a=("අ", ""), e=("එ", "ෙ"), i=("ඉ", "ි"), o=("ඔ", "ො"), u=("උ", "ු"))
IS_SIGN = lambda c: "\u0dca" <= c <= "\u0ddf"


def one_script(word):
    """The model sometimes mixes alphabets inside a word (ඩොක්tර): write those words in Sinhala."""
    if not (re.search("[a-z]", word) and re.search("[\u0d80-\u0dff]", word)):
        return word
    out, open_consonant = "", False        # open: a consonant that has no vowel sign yet
    for k, c in enumerate(word):
        after = word[k + 1:k + 2]
        if c in CONSONANT:
            out += CONSONANT[c] + ("" if after and (IS_SIGN(after) or after in VOWEL) else "\u0dca")
            open_consonant = after in VOWEL
        elif c in VOWEL:
            out += VOWEL[c][open_consonant or bool(out) and "\u0d9a" <= out[-1] <= "\u0dc6"]
            open_consonant = False
        else:
            out += c
    return re.sub("([\u0dcf-\u0ddf])[\u0dcf-\u0ddf]+", r"\1", out)


def transcribe(path, model=OURS):
    session, chars, blank = model
    audio, _ = librosa.load(path, sr=16000)
    out = []
    for a in pieces(audio):
        a = (a - a.mean()) / np.sqrt(a.var() + 1e-7)
        scores = session.run(None, {"audio": a.astype(np.float32)[None, None]})[0][0]
        if model is not ORIGINAL and WORDS is not None:
            scores = scores - scores.max(-1, keepdims=True)
            out.append(WORDS.decode(scores - np.log(np.exp(scores).sum(-1, keepdims=True)), beam_width=48).replace("\u2047", "").strip())
            continue
        ids = scores.argmax(-1)
        out.append("".join(chars[i] for k, i in enumerate(ids) if i != blank and (k == 0 or i != ids[k - 1])).strip())
    words = " ".join(out).split()
    return " ".join(map(one_script, words) if model is not ORIGINAL else words)


def certificate():
    """Browsers may refuse the microphone on http pages, so the page uses https with a certificate made on this computer."""
    cert, key = os.path.join(HERE, "cert.pem"), os.path.join(HERE, "key.pem")
    if not (os.path.exists(cert) and os.path.exists(key)):
        subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "800", "-subj", "/CN=localhost", "-keyout", key, "-out", cert,
                        "-addext", "subjectAltName=DNS:localhost,IP:127.0.0.1", "-addext", "extendedKeyUsage=serverAuth"], check=True, capture_output=True)
        os.chmod(key, 0o600)
    return dict(ssl_certfile=cert, ssl_keyfile=key, ssl_verify=False)


if __name__ == "__main__":
    assert [one_script(w) for w in ("ඩොක්tර", "rෙst\u0dca".replace("\u0dca", ""), "meeting", "ගෙදර", "pලෑන්")] == ["ඩොක්ට්ර", "රෙස්ට්", "meeting", "ගෙදර", "ප්ලෑන්"]
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    if sys.argv[1] == "--web":
        import gradio as gr
        models = {"Fine-tuned, latest (24 layers)": OURS}
        if os.path.isdir(LATEST):
            models["Fine-tuned, previous small (12 layers)"] = load(HERE)
        if os.path.isdir(os.path.join(HERE, "original")):
            ORIGINAL = models["Original (Meta omniASR, untouched)"] = load(os.path.join(HERE, "original"))
        SILENT = "No speech heard. If you recorded, allow the microphone for your browser in System Settings > Privacy & Security > Microphone."

        def run(path):
            if not path:
                raise gr.Error("Please record or upload something first.")
            texts = [transcribe(path, m) or SILENT for m in models.values()]
            return texts if len(texts) > 1 else texts[0]
        gr.Interface(run, gr.Audio(type="filepath", label="Speak or upload"), [gr.Textbox(label=name, lines=5) for name in models],
                     title="Sinhala speech to text", flagging_mode="never").launch(server_name="127.0.0.1", server_port=7861, **certificate())
    else:
        print(transcribe(sys.argv[1]))
