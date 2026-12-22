# Sinhala speech to text for noisy, everyday speech

Code, per-clip results and paper source for a compact Sinhala speech recogniser (omniASR-CTC-300M fine-tuned in two stages, with a word model), the SiWild test set, and its deployment on CPUs, Apple silicon, GPUs and AWS Lambda.

- Test set: [shanaka95/SiWild](https://huggingface.co/datasets/shanaka95/SiWild) (82 clips from 9 YouTube videos, test only)
- Models: [shanaka95/sinhala-stt](https://huggingface.co/shanaka95/sinhala-stt) (int8 ONNX, 24 and 12 layers, word model, PyTorch weights)
- Paper: `paper/main.tex` (6 pages) and `paper/supplement.tex` (full tables)

## Quick start
```
pip install onnxruntime librosa pyctcdecode https://github.com/kpu/kenlm/archive/master.zip
huggingface-cli download shanaka95/sinhala-stt --local-dir .
python transcribe.py recording.wav
```

This repository lets you check every number in the paper.

## Contents
| Folder | What it holds |
|---|---|
| `code/stage1/` | Stage-1 data packing (`prep.py`, `prepall.sh`, `seg_omni.py`), training (`train.py`), layer pruning (`prune.py`), int8 export (`export.py`) |
| `code/stage2/` | `train_t2_original.py`, the exact script of the released run; `train.py`, the same script plus `--seed` and `--no_real`, used for the seed and ablation runs; `run_seeds.sh`; `noisebank.py` |
| `code/data_and_lm/` | Word-model corpus (`lm_corpus.py`, `lm_filter.py`), training-only noise bank (`noisebank.py`) |
| `code/server_eval/` | GPU scoring (`bench.py`, `bench_lm.py`, `lm_eval.py`), stage-2 labelling (`build_extra.py`, `label_parl.py`, `parl_align.py`), public test splits (`build_pub.py`), job scripts (`run_exp.sh`, `run_pub.sh`, `speed_gpu.sh`) |
| `eval/` | SiWild cutting (`make_clips.py`), the transcription pages (`review.py`, `make_pass2.py`), CPU scoring (`eval_lm.py`, `speed_cpu.py`), Qwen3 scoring (`qwen/run_qwen.py`), contamination checks (`checks/`), and `analyze.py` + `make_tables.py`, which turn per-clip outputs into every table and number |
| `eval/results/` | Every system's per-clip output on every test set, plus timing files (`speed/`) |
| `eval/*.jsonl`, `eval/ytnoisy/` | Test-set manifests (references) and the SiWild drafting files |
| `deploy/lambda/` | AWS Lambda container (`Dockerfile`, `handler.py`) and the latency benchmark (`lambda_bench.py`) |
| `paper/` | LaTeX source; every number comes from `paper/tables/numbers.tex` |
| `SHA256SUMS` | Checksums of the released model files |

SiWild references come from the blind second pass (`eval/ytnoisy/adjudicated.json`; `pass2_items.json` holds what the annotator saw and the hidden system order). `adjudicated.as_saved.json` is the file as saved; one entry, a verbatim copy of a system line with a non-word, was reverted to the pass-1 text on re-listening.

## Regenerating the paper's numbers (no GPU needed)
```
cd eval
uv run --with cmudict --with rapidfuzz --with numpy python analyze.py   # -> results/summary.md, summary.json
python3 make_tables.py                                                 # -> ../paper/tables/*.tex, numbers.tex
```
`analyze.py` reads only references (manifests) and saved hypotheses. Every number in the paper's text comes from `tables/numbers.tex`. An unknown key stops the LaTeX build.

## Training commands (as run)
- Stage 1, on one RTX 3060 12 GB: `train.py --layers 24 --steps 5000 --eval 500 --lr 7e-5 --sec 45 --accum 2 --vram 6.8 --patience 4 --out runs/teacher24`
- Stage 2, on one RTX A4000 16 GB: `train.py --base runs/teacher24/best --layers 24 --steps 20000 --eval 1000 --lr 5e-5 --sec 90 --accum 2 --vram 15 --casual .6 --patience 6 --out runs/t2`. The best checkpoint is at step 19,000, validation CER 19.28.
- 12-layer model (stage-1 data only), in three steps:
  1. `prune.py runs/teacher24/best 12` keeps layers [0,1,3,6,7,9,11,13,15,17,19,23].
  2. `train.py --base runs/teacher24/best --keep "$(cat keep.json)" --teacher runs/teacher24/best --steps 14000 --eval 1000 --lr 1e-4 --sec 80 --patience 5 --out runs/si12`
  3. `train.py --base runs/si12/best --layers 12 --teacher runs/teacher24/best --steps 24000 --eval 1000 --lr 8e-5 --sec 80 --patience 8 --out runs/si12b`, then `export.py runs/si12b/best` (int8 file md5 3f93d388...)
- Seeds and the no-noise ablation: `code/stage2/run_seeds.sh`

## Environment
- GPU scoring: RTX A4000 16 GB, driver 595, Python 3.11.18, PyTorch 2.8.0+cu128, Transformers 5.27.1, ONNX Runtime 1.32.0
- CPU scoring: Apple M3, 8 cores, 24 GB; Qwen3-ASR through mlx-audio

## Data needed for training (not redistributed here)
- SPEAK-ASR/openslr-sinhala-asr, SPEAK-ASR/youtube-sinhala-asr, SPEAK-ASR/biz-brains-academy-sinhala
- facebook/omnilingual-asr-corpus (sin_Sinh)
- anonymous-asr-review/sinhala-code-switched-asr
- WorldSpeech si_lk (CC BY-NC 4.0)
- YODAS2 si000
- LibriSpeech dev-clean and dev-other
- MUSAN and RIRS_NOISES
- FineWeb-2 sin_Sinh and Sinhala Wikipedia, for the word model
- The 3.4 h of podcast clips came from public YouTube videos and are not redistributed

## Licences
- Code: MIT
- SiWild: see `siwild/README.md`
- Model weights: research use only, because stage 2 includes CC BY-NC 4.0 data
