# usage: python bench.py <kind> <model_id> [name]   appends to results.json
import sys,json,time,re,os,glob,torch,librosa,numpy as np
from jiwer import wer,cer
from norm import norm,skel
kind,mid=sys.argv[1:3]; name=sys.argv[3] if len(sys.argv)>3 else mid
dev="cuda"; dt=torch.float16
def chunks(a,m=28*16000):
    "split >28 s audio at the quietest 0.2 s point (same cut points for every model)"
    r=[]
    while len(a)>m:
        s=a[m//2:m]; e=np.convolve(s**2,np.ones(3200),"valid")[::160]; c=m//2+int(e.argmin())*160+1600; r.append(a[:c]); a=a[c:]
    return r+[a]
if kind in("own","own_int8"): # our model: run dir from train.py; own_int8 = its ONNX int8 export on CPU
    from train import CHARS,decode,znorm; assert json.load(open(mid+"/chars.json"))==CHARS
    if kind=="own":
        from transformers import AutoModelForCTC; m=AutoModelForCTC.from_pretrained(mid,dtype=dt).to(dev).eval()
        def asr(a): return decode(m(input_values=torch.from_numpy(znorm(a).astype("f4"))[None,None].to(dev,dt)).logits[0].argmax(-1).tolist())
    else:
        import onnxruntime as ort; m=torch.nn.Module(); so=ort.SessionOptions(); so.intra_op_num_threads=4; S0=ort.InferenceSession(mid+"/model.int8.onnx",so,providers=["CPUExecutionProvider"])
        def asr(a): return decode(S0.run(None,{"audio":znorm(a).astype("f4")[None,None]})[0][0].argmax(-1).tolist())
elif kind in("whisper","whisper_lora"):
    from transformers import WhisperForConditionalGeneration as W,WhisperProcessor as WP
    base="openai/whisper-medium" if kind=="whisper_lora" else mid
    try: pr=WP.from_pretrained(mid)
    except Exception: pr=WP.from_pretrained(sys.argv[4] if len(sys.argv)>4 else "openai/whisper-small")
    m=W.from_pretrained(base,dtype=dt)
    if kind=="whisper_lora":
        from peft import PeftModel; m=PeftModel.from_pretrained(m,mid).merge_and_unload()
    m=m.to(dev,dt).eval(); g=m.generation_config; g.forced_decoder_ids=None; g.suppress_tokens=None
    if not getattr(g,"lang_to_id",None):
        from transformers import GenerationConfig; m.generation_config=GenerationConfig.from_pretrained("openai/whisper-large-v3" if m.config.vocab_size==51866 else "openai/whisper-small") # v3 token ids are shifted by one
    def asr(a):
        x=pr.feature_extractor(a,sampling_rate=16000,return_tensors="pt").input_features.to(dev,dt)
        return pr.tokenizer.decode(m.generate(x,max_length=None,language="si",task="transcribe",num_beams=int(os.environ.get("BEAMS",1)),max_new_tokens=440)[0],skip_special_tokens=True)
else:
    from transformers import AutoProcessor,AutoModelForCTC
    if kind=="mms":
        pr=AutoProcessor.from_pretrained(mid,target_lang="sin"); m=AutoModelForCTC.from_pretrained(mid,target_lang="sin",ignore_mismatched_sizes=True,dtype=dt)
    elif kind=="omni_llm":
        from transformers import AutoModel,AutoModelForSpeechSeq2Seq,AutoModelForMultimodalLM
        pr=AutoProcessor.from_pretrained(mid)
        import transformers; m=getattr(transformers,json.load(open(__import__("huggingface_hub").hf_hub_download(mid,"config.json")))["architectures"][0]).from_pretrained(mid,dtype=torch.bfloat16); dt=torch.bfloat16
    else: pr=AutoProcessor.from_pretrained(mid); m=AutoModelForCTC.from_pretrained(mid,dtype=dt)
    m=m.to(dev).eval()
    def asr(a):
        if kind=="omni_llm":
            x=pr.apply_transcription_request(audio=a,language="sin_Sinh").to(dev,dtype=dt); return pr.decode(m.generate(**x,max_new_tokens=440)[:,x["input_ids"].shape[1]:],skip_special_tokens=True)[0]
        x=pr(a,sampling_rate=16000,return_tensors="pt").to(dev,dt); return pr.decode(m.generate(**x),skip_special_tokens=True)[0] if kind=="omni_ctc" else pr.batch_decode(m(**x).logits.argmax(-1))[0]
par=sum(p.numel() for p in m.parameters()); rows=[json.loads(l) for l in open(os.environ.get("MANIFEST","testset/manifest.jsonl"))]
with torch.inference_mode():
    asr(np.random.randn(16000*5).astype("f")*.01); torch.cuda.reset_peak_memory_stats()
    for r in rows:
        a,_=librosa.load(r["path"],sr=16000); torch.cuda.synchronize(); t=time.perf_counter()
        r["hyp"]=" ".join(asr(c) for c in chunks(a)); torch.cuda.synchronize(); r["t"]=time.perf_counter()-t
def score(x):
    R=[norm(r["text"]) for r in x];H=[norm(r["hyp"]) for r in x]
    en=[(w,set(h.split())) for q,h in zip(R,H) for w in q.split() if re.fullmatch("[a-z]{2,}",w)]
    return dict(n=len(x),wer=round(100*wer(R,H),1),cer=round(100*cer(R,H),1),cer_nospace=round(100*cer([q.replace(" ","") for q in R],[h.replace(" ","") for h in H]),1),skel_cer=round(100*cer([skel(r["text"]) for r in x],[skel(r["hyp"]) for r in x]),1),latin_recall=round(100*sum(w in h for w,h in en)/len(en),1) if en else None,rtf=round(sum(r["t"] for r in x)/sum(r["dur"] for r in x),4),p95_s=round(float(np.percentile([r["t"] for r in x],95)),2))
S={k:score([r for r in rows if r["set"]==k]) for k in dict.fromkeys(r["set"] for r in rows)}
if any(r["set"]=="youtube" for r in rows): S["youtube_mixed"]=score([r for r in rows if r["set"]=="youtube" and r["mixed"]]);S["youtube_plain"]=score([r for r in rows if r["set"]=="youtube" and not r["mixed"]])
RJ=os.environ.get("RESULTS","results.json"); res=json.load(open(RJ)) if os.path.exists(RJ) else {}
res[name]=dict(kind=kind,model=mid,params_M=round(par/1e6,1),vram_MB=round(torch.cuda.max_memory_allocated()/2**20),sets=S,hyps=[[r["path"].split("/")[-1],r["hyp"]] for r in rows],t=[round(r["t"],4) for r in rows],audio_s=round(sum(len(librosa.load(r["path"],sr=16000)[0]) for r in rows)/16000,2) if os.environ.get("SPEED") else None,gpu=torch.cuda.get_device_name())
json.dump(res,open(RJ,"w"),ensure_ascii=False,indent=0)
print("##",name,res[name]["params_M"],"M",res[name]["vram_MB"],"MB");[print("  ",k,v) for k,v in S.items()]
