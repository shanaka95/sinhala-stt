# Baseline on Lambda: SPEAK-ASR Whisper-medium as CTranslate2 int8. Build context: a folder holding this Dockerfile, handler.py and model/ (eval/prep_cpu_variants.py -> cpu_models/speak_ct2).
#   docker build --platform linux/arm64 --provenance=false -t speak-asr-lambda .
FROM public.ecr.aws/lambda/python:3.12-arm64
RUN pip install --no-cache-dir faster-whisper==1.2.1 numpy
COPY model/ ${LAMBDA_TASK_ROOT}/model/
COPY handler.py ${LAMBDA_TASK_ROOT}/
CMD ["handler.handler"]
