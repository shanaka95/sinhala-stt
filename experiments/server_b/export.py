# python export.py <run_dir>: writes model.int8.onnx (dynamic int8 MatMul weights, float convs) next to the checkpoint
import sys,os,torch,numpy as np,onnxruntime as ort
from transformers import AutoModelForCTC
from onnxruntime.quantization import quantize_dynamic,QuantType
d=sys.argv[1]; m=AutoModelForCTC.from_pretrained(d,dtype=torch.float32,attn_implementation="eager").eval()
class W(torch.nn.Module):
    def __init__(s): super().__init__(); s.m=m
    def forward(s,audio): return s.m(input_values=audio).logits
x=torch.randn(1,1,80000); T=torch.export.Dim("T",min=4000,max=480000)
torch.onnx.export(W(),(x,),d+"/model.onnx",input_names=["audio"],output_names=["logits"],dynamic_shapes={"audio":{2:T}},dynamo=True,external_data=False,opset_version=18)
quantize_dynamic(d+"/model.onnx",d+"/model.int8.onnx",weight_type=QuantType.QInt8,op_types_to_quantize=["MatMul","Gemm"],per_channel=True)
y=torch.randn(1,1,112345); a=m(input_values=y).logits.detach().numpy(); b=ort.InferenceSession(d+"/model.onnx").run(None,{"audio":y.numpy()})[0]; assert np.abs(a-b).max()<1e-2,np.abs(a-b).max()
os.remove(d+"/model.onnx"); print("int8 MB",os.path.getsize(d+"/model.int8.onnx")/1e6)
