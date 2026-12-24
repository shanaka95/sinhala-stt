"""label_parl.py: WorldSpeech si_lk (Sri Lankan parliament) -> our teacher's transcript for every clip + agreement with the repaired official record.
Writes data2/parl.bin (16 kHz FLAC, every clip) and data2/parl.jsonl (o,n,d,t=record,hyp,cer,snr,split); filtering happens later."""
import glob,io,json,re,sys,numpy as np,soundfile as sf,torch,librosa,pyarrow.parquet as pq
sys.path.insert(0,"/workspace/stt"); from train import decode,znorm,collate; from norm import norm; from jiwer import cer
from transformers import AutoModelForCTC
m=AutoModelForCTC.from_pretrained("/workspace/stt/runs/teacher24/best",dtype=torch.float16).cuda().eval()
def fix(t): return norm(re.sub(r"\u0dca\s+(?=[රය])","\u0dca",t))   # "ප් රශ්නය" -> "ප්රශ්නය" (lost joiner became a space)
assert fix("ප් රශ්නය සාමාන් ය")=="ප්රශ්නය සාමාන්ය"
def asr(A):
    x,k,_=collate([(znorm(a),"") for a in A]); k=k.cuda()
    with torch.inference_mode(): g=m(input_values=x.cuda().half(),padding_mask=k).logits
    L=m._get_output_attention_mask(k,target_length=g.shape[1]).sum(-1); g=g.argmax(-1).cpu(); return [decode(g[j,:L[j]].tolist()) for j in range(len(A))]
B=open("/workspace/stt/data2/parl.bin","wb"); J=open("/workspace/stt/data2/parl.jsonl","w",encoding="utf8"); n=0
for f in sorted(glob.glob("/workspace/stt/data2/ws/data/si_lk/*.parquet")):
    pf=pq.ParquetFile(f); split="test" if "/test-" in f else "train"
    for rb in pf.iter_batches(batch_size=8,columns=["audio","human_transcript","snr","duration","segment_id","session_date"]):
        R=rb.to_pylist(); A=[]
        for r in R:
            a,sr=sf.read(io.BytesIO(r["audio"]["bytes"]),dtype="float32",always_2d=True); A.append(librosa.resample(a.mean(1),orig_sr=sr,target_sr=16000))
        H=asr(A)
        for r,a,h in zip(R,A,H):
            t=fix(r["human_transcript"]); o=io.BytesIO(); sf.write(o,a,16000,format="FLAC",subtype="PCM_16"); b=o.getvalue(); off=B.tell(); B.write(b)
            J.write(json.dumps(dict(o=off,n=len(b),d=round(len(a)/16000,2),t=t,hyp=h,cer=round(cer(t,h),3) if t else 1.,snr=round(r["snr"],1),id=r["segment_id"],date=r["session_date"],split=split),ensure_ascii=False)+"\n"); n+=1
        if n%800<8: print(f.split("/")[-1],n,flush=True)
print("PARLDONE",n)
