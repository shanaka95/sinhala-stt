"""check_show.py DIR: our recogniser (teacher + small word model) hears each showcase clip; letters heard differently from the text (numbers/English are written the way tts.py reads them)."""
import sys,json,glob,os,re,numpy as np,torch,librosa
sys.path.insert(0,"/workspace/stt"); sys.path.insert(0,"/workspace/app"); from train import CHARS,znorm; from norm import norm; from jiwer import cer
from english_si import read_english; from numbers_si import read_numbers
from transformers import AutoModelForCTC; from pyctcdecode import build_ctcdecoder
m=AutoModelForCTC.from_pretrained("/workspace/stt/runs/teacher24/best",dtype=torch.float16).cuda().eval()
d=build_ctcdecoder(["","\u2047"]+CHARS[2:],"/workspace/stt/data2/lm/lm4s.bin",[w.strip() for w in open("/workspace/stt/data2/lm/unigrams.txt")],alpha=.6,beta=1.)
T={x["name"]:x["text"] for x in json.load(open(sys.argv[1]+"/texts.json"))}
for f in sorted(glob.glob(sys.argv[1]+"/*/*.wav")):
    n=os.path.basename(f)[:-4]; a,_=librosa.load(f,sr=16000)
    with torch.inference_mode(): L=m(input_values=torch.from_numpy(znorm(a).astype("f4"))[None,None].cuda().half()).logits[0].float().log_softmax(-1).cpu().numpy()
    ref=norm(read_english(read_numbers(re.sub(r"\[\w+\]","",T[n])))); h=norm(d.decode(L,beam_width=48)); e=cer(ref.replace(" ",""),h.replace(" ",""))
    print("  REF",ref,"\n  HYP",h) if e>.08 else None; print(f"{f.split('/')[-2]:5s} {n:18s} {len(a)/16000:5.1f}s letters differ {100*e:4.1f}%"+("  <-- check" if e>.08 else ""),flush=True)
