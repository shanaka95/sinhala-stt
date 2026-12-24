"""prep_cpu_variants.py: int8 CPU builds of the strongest baselines, in the runtimes people use to serve them, into cpu_models/ (not redistributed).
SPEAK-ASR (LoRA merged into whisper-medium) and kasunw whisper-large-v3 -> CTranslate2 int8 (faster-whisper); janiduchamika XLS-R -> ONNX int8 (dynamic quantisation,
the same recipe as our model.int8.onnx)."""
import os, subprocess, torch
from transformers import WhisperForConditionalGeneration as W, WhisperProcessor as WP, AutoModelForCTC, AutoProcessor
from peft import PeftModel
O = "cpu_models"
if not os.path.exists(f"{O}/speak_ct2/model.bin"):
    m = PeftModel.from_pretrained(W.from_pretrained("openai/whisper-medium", dtype=torch.float32), "SPEAK-ASR/whisper-si-exp-10-medium-all").merge_and_unload()
    m.save_pretrained(f"{O}/speak_merged"); WP.from_pretrained("openai/whisper-medium").save_pretrained(f"{O}/speak_merged")
    subprocess.run(["ct2-transformers-converter", "--model", f"{O}/speak_merged", "--output_dir", f"{O}/speak_ct2", "--quantization", "int8"], check=True); subprocess.run(["cp", f"{O}/speak_merged/tokenizer.json", f"{O}/speak_ct2/"], check=True)
if not os.path.exists(f"{O}/kasunw_ct2/model.bin"):
    subprocess.run(["ct2-transformers-converter", "--model", "kasunw/whisper-large-v3-sinhala", "--output_dir", f"{O}/kasunw_ct2", "--quantization", "int8"], check=True)
    if not os.path.exists(f"{O}/kasunw_ct2/tokenizer.json"):
        from huggingface_hub import hf_hub_download as d
        for f in ("tokenizer.json", "preprocessor_config.json"):
            try: subprocess.run(["cp", d("kasunw/whisper-large-v3-sinhala", f), f"{O}/kasunw_ct2/"], check=True)
            except Exception: subprocess.run(["cp", d("openai/whisper-large-v3", f), f"{O}/kasunw_ct2/"], check=True)
J = "janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k"
if not os.path.exists(f"{O}/janidu_onnx/model.int8.onnx"):
    os.makedirs(f"{O}/janidu_onnx", exist_ok=True); m = AutoModelForCTC.from_pretrained(J, dtype=torch.float32).eval(); AutoProcessor.from_pretrained(J).save_pretrained(f"{O}/janidu_onnx")
    torch.onnx.export(m, (torch.randn(1, 16000),), f"{O}/janidu_onnx/model.onnx", input_names=["input_values"], output_names=["logits"],
                      dynamic_axes={"input_values": {1: "t"}, "logits": {1: "f"}}, opset_version=17, dynamo=False)
    from onnxruntime.quantization import quantize_dynamic, QuantType
    quantize_dynamic(f"{O}/janidu_onnx/model.onnx", f"{O}/janidu_onnx/model.int8.onnx", weight_type=QuantType.QInt8); os.remove(f"{O}/janidu_onnx/model.onnx")
print("ok", sorted(os.listdir(O)))
