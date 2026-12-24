# Experiment record (Sinhala STT paper)

This folder and `eval/results/` hold every measured result behind the paper. Rule: **results are only ever appended or added, never overwritten or deleted**. A rerun gets a new file or new lines, and old runs stay. `lambda.jsonl` is opened in append mode, and superseded runs are kept and labelled `cold-superseded` by `lsumm.py`.

Last full snapshot: 2026-12-24 (server c copied after the 12:00 check).

## Where things live

| Location | What |
|---|---|
| `eval/results/*.json` | Accuracy results per test set (CER/WER, per-clip outputs). They are the inputs to `analyze.py`. |
| `eval/results/summary.json`, `summary.md` | Everything the paper quotes, computed by `eval/analyze.py`: main table, bootstrap CIs, ablation, SiWild references. |
| `eval/results/speed/` | All speed and cost runs (see below). |
| `eval/checks/` | Contamination and overlap checks (`contam_*.json`, `lm_overlap.json`) with the scripts that made them. |
| `eval/qwen/*.log` | Qwen3-ASR runs on the Mac (accuracy and 3 speed reps). |
| `eval/*.log` | CPU speed logs: `speed_cpu_others.log`, `speed_cpu_kasunw.log`, `speed_mac.log`, `segments.log`. |
| `deploy/lambda/*.log` | Logs of every Lambda benchmark queue: `matrix`, `after_cpu`, `after_cpu_resume`, `after_threads`, `rep_rest`, `redo_speak_cold`, `extra_reps`. The `.sh` file with the same name is the exact queue that ran. |
| `experiments/server_c/` | Copy of every text file on GPU server c, `/workspace/stt`, without models, audio or envs: training and eval scripts, all `run_*.log`, `results_*.json` (including `results_noisy`, `results_c` and `results_draft`, which exist only there), seed-run logs (`seeds/`), LM build logs (`data2/lm/`), data manifests, the parliament labels (`data2/parl.jsonl`), the test-set manifests and the GPU speed reps. |
| `experiments/scratchpad_archive_2026-12-24/` | Snapshot of the session's working scripts and ad-hoc analyses, including the CT2 thread diagnosis `diag_ct2*.py`. It also holds some TTS work. Local only. Files containing keys or tokens were removed. |
| `paper/reviews.md` | All review rounds: perspective, findings, fixes. |
| `paper/LIMITATIONS.md` | Remaining limitations report. |
| `paper/old/` | Earlier paper text before major rewrites. |

## Speed and cost (`eval/results/speed/`)

| File | Experiment | Hardware |
|---|---|---|
| `speed_rep{1,2,3}.json` | GPU timing, 3 repeats, all systems | RTX A4000 (server c). Env in `speed_env.txt`: driver 595.112.07, Python 3.11.18, torch 2.8.0+cu128 |
| `speed_qwen_rep{1,2,3}.json` | Qwen3-ASR timing, 3 repeats | Mac (MLX 8-bit) |
| `speed_cpu.json` | Our int8 ONNX on CPU | Mac CPU |
| `cpu_others.json` | Competitors on CPU (CT2 int8 / ONNX) | Mac CPU |
| `whisper_tokens.json` | Whisper output token counts, used for decode cost | none |
| `lambda.jsonl` | **Every** Lambda request: function, memory, threads/spin, cold/warm, pass id, durations, RTF, transcript. Append-only. | AWS Lambda ap-south-1, Arm and x86 |
| `lambda.raw.jsonl` | First Lambda run before the record format was fixed; kept for history | AWS Lambda |
| `lambda_summary.json` | Made by `deploy/lambda/lsumm.py` from `lambda.jsonl`. Keys `fn\|mem\|warm\|lm\|t{threads}s{spin}`; per-pass RTF in `rtf_passes` | none |

To regenerate the summaries and tables:

```
cd deploy/lambda && uv run -q --with numpy --with rapidfuzz --with cmudict python lsumm.py
cd eval && uv run -q --with cmudict --with rapidfuzz --with numpy python analyze.py && python3 make_tables.py
cd paper && tectonic -X compile --keep-logs main.tex
```

## Lambda findings log (keep updated)

- **Default threads (2–4 GB):** ONNX Runtime starts one spinning thread per visible core, but the quota is 1 vCPU per 1,769 MB. Our 4 GB RTF is 0.28, and the 12-layer model varies 0.21–0.45 between passes.
- **Pinned threads, spin off:** threads = memory/1769.
  - 24-layer, 4 GB: 0.155 over 3 passes (0.153–0.157).
  - 12-layer, 4 GB: 0.127.
  - 2 GB: 0.335 (24L) and 0.257 (12L).
- **10 GB, ours:**
  - default is steady: 24L passes 0.096–0.105;
  - pinned to 5 threads is about a third faster in most passes, but 1 in 4 passes ran uniformly about 2× slower: 24L 0.064/0.139/0.064/0.064, 12L 0.052/0.051/0.095/0.052;
  - each pass is one Lambda environment, so this is most likely host variation (not proven).
- **SPEAK-ASR (CT2 int8):**
  - pinning helps at 4 GB: 2.59 → 2.36;
  - mixed at 2 GB: default 4.48–4.75, pinned 4.18 and 4.78;
  - **hurts at 10 GB:** default 1.23/1.33/1.88, pinned 5 threads 4.31/3.04.
  - Decision: report each system at its own best measured setting and show both settings in the full table.
- **Final, 2026-12-24 13:15, after `extra_reps.sh`:**
  - SPEAK-ASR pinned: 2 GB 4.18/4.78/4.80; 4 GB 2.36/2.35/2.54; 10 GB 4.31/3.04/3.04.
  - SPEAK-ASR default, 10 GB: 1.23/1.33/1.88/1.20.
  - Ours, 10 GB, pinned: 24L 0.068/0.146/0.068/0.069/0.068; 12L 0.061/0.059/0.107/0.061/0.052.
  - Ours, 10 GB, default: 24L 0.100/0.100/0.101/0.111/0.101.
- **Paper choice:** each system at its faster setting by pooled RTF (`make_tables.py` BEST): ours pinned at every size; SPEAK-ASR pinned at 2 GB and default at 10 GB.
- **Cost:** SPEAK-ASR costs 14–17x ours per audio hour ($0.440 vs $0.032 at 2 GB, $0.677 vs $0.040 at 10 GB).
- **Incidents:**
  - AWS SSO expiry on 2026-12-23 ~20:10 lost one queue segment; nothing partial was written, and it was rerun in `rep_rest.sh`.
  - SSO expiry on 2026-12-24 ~10:00 paused `extra_reps.sh`; it resumed 10:10 after login.

## Independent validation (2026-12-24)
- `eval/validate_claims.py` re-derives the paper's numbers from raw logs and records; output in `eval/results/validation.json` (774 checks, 1 rounding mismatch).
- CPU int8 rerun: `eval/results_rerun/` with environment `env.txt` (ONNX Runtime 1.32.0, librosa 0.11.0, numpy 1.26.4); determinism test `eval/det_cpu.py`. Older runs, environment unrecorded, in `eval/results/superseded/`.
- Server a and b STT logs, copied from `sinhala-tts/server_backup`, are in `experiments/server_a/` (stage 1, 12-layer distillation) and `experiments/server_b/` (stage 2, `t2.log`).
- Final panel review (2026-12-24): package in `paper/review_final/`; new analyses in `eval/analyze.py` T11 (English/no-English SiWild split, per-video sign test, utterance-level babble bootstrap, Holm over all reported comparisons, clean-clip CER against the word-model corpus, int8 equivalence); `eval/results/siwild_latin_tokens.tsv`; validator V8 (`eval/results/validation.2026-12-24-1510.json`, 787 checks, 1 rounding mismatch). Earlier validation record: `eval/results/superseded/validation.2026-12-23.json`.
- Independent reviews round 19 (2026-12-24): `paper/review_final/independent2/`; `eval/analyze.py` T12 (SiWild without the two sung clips) and `make_tables.py` `costratio_same_min` (Lambda cost ratio at equal memory and threads); validator `eval/results/validation.2026-12-24-1554.json` (787 checks, same 1 rounding mismatch).

## Keeping it safe

- Copy new server results with `experiments/sync_server_c.sh` (only text results, no models or audio, no keys).
- After each queue, push to the GitHub release repo (shanaka95/sinhala-stt). That includes `eval/results/` and `experiments/server_c/`, without `data2/` or the scratchpad archive.
