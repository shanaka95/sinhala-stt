# Build from sinhala-stt/:  docker build --platform linux/arm64 --provenance=false -f deploy/lambda/Dockerfile --build-arg LAYERS=24 -t sinhala-stt-lambda:24 .
# LAYERS=24 ships latest/ (24-layer int8); LAYERS=12 leaves it out, so transcribe.py loads the 12-layer model.int8.onnx at the top level.
FROM public.ecr.aws/lambda/python:3.12-arm64 AS build
ARG LAYERS=24
RUN dnf install -y gcc-c++ cmake zlib-devel bzip2-devel xz-devel >/dev/null && \
    pip install --no-cache-dir --target /deps onnxruntime==1.32.0 numpy pyctcdecode https://github.com/kpu/kenlm/archive/master.zip
COPY model.int8.onnx /pick/
COPY latest/model.int8.onnx latest/chars.json /pick/latest/
RUN if [ "$LAYERS" = "24" ]; then rm /pick/model.int8.onnx; else rm -r /pick/latest; fi

FROM public.ecr.aws/lambda/python:3.12-arm64
COPY --from=build /deps ${LAMBDA_TASK_ROOT}/
COPY --from=build /pick/ ${LAMBDA_TASK_ROOT}/
COPY transcribe.py chars.json lm.bin lm_words.txt deploy/lambda/handler.py ${LAMBDA_TASK_ROOT}/
CMD ["handler.handler"]
