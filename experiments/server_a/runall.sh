cd /workspace/stt; . .venv/bin/activate; export HF_HOME=/workspace/stt/hf HF_HUB_DISABLE_PROGRESS_BARS=1 TRANSFORMERS_VERBOSITY=error
rm -rf results.json testset; python build_test.py
run(){ echo ">> $*"; timeout 1500 python bench.py "$@" 2>&1 | grep -v Loading | tail -8; df --output=avail -BG / | tail -1; }
run whisper SinhaSpeech/whisper-small-sinhala-run12-best
run omni_ctc hf-audio/omniasr-ctc-300m-v2
run whisper heymeowcat/whisper-small-sinhala
run whisper Ransaka/whisper-tiny-sinhala-20k-8k-steps-v2
run ctc janiduchamika/wav2vec2-xls-r-300m-sinhala-general-185k
run whisper_lora SPEAK-ASR/whisper-si-exp-10-medium-all
run whisper Lingalingeswaran/whisper-small-sinhala
run ctc TriLinSL/w2v-bert-2.0-sinhala-30h; rm -rf hf/hub/models--TriLinSL*
run mms facebook/mms-1b-all; rm -rf hf/hub/models--facebook--mms*
run omni_ctc hf-audio/omniasr-ctc-1b-v2; rm -rf hf/hub/models--hf-audio--omniasr-ctc-1b*
run omni_llm hf-audio/omniasr-llm-300m-v2; rm -rf hf/hub/models--hf-audio--omniasr-llm*
run whisper kasunw/whisper-large-v3-sinhala kasunw/whisper-large-v3-sinhala openai/whisper-large-v3; rm -rf hf/hub/models--kasunw*
echo ALLDONE
