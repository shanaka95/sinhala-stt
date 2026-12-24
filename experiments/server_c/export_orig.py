"""export_orig.py: the untouched omniASR model in the same int8 format as ours, checked against its own Python code on real clips."""
import torch,json,numpy as np,onnxruntime as ort,os,librosa
from transformers import AutoModelForCTC,AutoProcessor
from onnxruntime.quantization import quantize_dynamic,QuantType
I="hf-audio/omniasr-ctc-300m-v2"; d="/workspace/stt/runs/orig"; os.makedirs(d,exist_ok=True)
m=AutoModelForCTC.from_pretrained(I,dtype=torch.float32,attn_implementation="eager").eval(); pr=AutoProcessor.from_pretrained(I); tk=pr.tokenizer; n=m.config.vocab_size
class W(torch.nn.Module):
    def __init__(s): super().__init__(); s.m=m
    def forward(s,audio): return s.m(input_values=audio).logits
T=torch.export.Dim("T",min=4000,max=480000)
torch.onnx.export(W(),(torch.randn(1,1,80000),),d+"/model.onnx",input_names=["audio"],output_names=["logits"],dynamic_shapes={"audio":{2:T}},dynamo=True,external_data=False,opset_version=18)
quantize_dynamic(d+"/model.onnx",d+"/original.int8.onnx",weight_type=QuantType.QInt8,op_types_to_quantize=["MatMul","Gemm"],per_channel=True); os.remove(d+"/model.onnx")
blank=m.config.pad_token_id; sp=set(tk.all_special_ids)|{blank}; C=["" if i in sp else tk.decode([i]) for i in range(n)]; raw=tk.convert_ids_to_tokens(list(range(n)))
for i,x in enumerate(raw):
    if x in("|","▁"," "): C[i]=" "
json.dump(dict(blank=blank,chars=C),open(d+"/original.chars.json","w"),ensure_ascii=False)
S=ort.InferenceSession(d+"/original.int8.onnx",providers=["CPUExecutionProvider"]); print("blank",blank,"vocab",n,"MB",os.path.getsize(d+"/original.int8.onnx")/1e6)
R=[json.loads(l) for l in open("/workspace/stt/testset/manifest.jsonl")]
for r in R[::30]:
    a,_=librosa.load(r["path"],sr=16000); x=pr(a,sampling_rate=16000,return_tensors="pt"); g=pr.decode(m.generate(**x),skip_special_tokens=True)
    z=(a-a.mean())/np.sqrt(a.var()+1e-7); ids=S.run(None,{"audio":z.astype("f4")[None,None]})[0][0].argmax(-1); t="".join(C[i] for k,i in enumerate(ids) if i!=blank and(k==0 or i!=ids[k-1])); print("CODE",g,"\nONNX",t,"\nTRUE",r["text"])
