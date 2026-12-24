# Independent review: deployment and systems claims

Reviewer angle: production ML engineer (AWS Lambda, ONNX Runtime int8 on CPU, GPU serving). I recomputed every number from the raw logs with my own script and did not reuse `lsumm.py`, `make_tables.py` or `validate_claims.py`. Script: `/private/tmp/claude-502/s/782359260099/scratchpad/recomp.py`. Nothing was run on AWS, and no paper, code or result file was changed.

## Verdict

**Every number checks out. Two claims need narrower wording. Nothing is blocking if the wording is fixed.**

- All speed, RTF, cold-start, memory and cost numbers in `tables/deploy.tex`, `tables/full_lambda.tex`, `tables/full_speed.tex` and `results.tex` §Speed come out of `eval/results/speed/*.json(l)` exactly, to the printed precision.
- The prices match the official AWS price list for ap-south-1.
- The Lambda method is careful:
  - both systems got the same 82 clips, the same client, the same memory sizes, the same cold-start method and the same price formula;
  - both systems were run with default threads and with threads pinned;
  - slow passes were kept in the mean;
  - excluded runs are kept in the log and labelled.

The weak points are about what the numbers are taken to mean:

1. "Less than a tenth of SPEAK-ASR's Lambda cost" compares against one SPEAK-ASR setup: CTranslate2 int8, Arm only. The authors' own M3 data show this is not Whisper's fastest CPU path. Also, one matched setting is only 9.1x apart.
2. "Faster than real time" holds only for warm requests on clips of 5–15 s. Cold requests, long audio, payload limits and the 2 GB memory ceiling are not discussed.

## What I recomputed (all match)

| Item | Paper | Recomputed from raw | Source |
|---|---|---|---|
| Ours 24L Arm 2 GB, pinned: RTF / median / p90 / $ | 0.335 / 3.48 / 4.84 / 0.032 | 0.335 / 3.48 / 4.84 / 0.0322 | lambda.jsonl, 243 warm rows, 3 passes (0.333, 0.332, 0.339) |
| Ours 24L Arm 4 GB, default → pinned | 0.283 → 0.155 | 0.283 → 0.155 (passes 0.156, 0.157, 0.153) | same |
| Ours 24L Arm 10 GB, pinned: RTF ± s.d. / median / p90 / $ | 0.084 ± 0.035 / 0.76 / 1.50 / 0.040 | 0.084 ± 0.035 / 0.76 / 1.50 / 0.0404 (passes 0.068, **0.146**, 0.068, 0.069, 0.068) | same |
| Ours 24L Arm 10 GB, default | 0.103 ± 0.005, $0.049 | 0.103 ± 0.005, $0.0493 | same |
| Ours 12L Arm 2 GB / 10 GB, pinned | 0.257 / 0.068, $0.025 / $0.033 | 0.257 / 0.068, $0.0247 / $0.0328 | same |
| Ours 24L x86 2 / 4 / 10 GB, default | 0.458 / 0.278 / 0.119, $0.055 / $0.067 / $0.071 | 0.458 / 0.278 / 0.119, $0.0550 / $0.0669 / $0.0712 | same |
| SPEAK-ASR 2 GB pinned / 4 GB pinned / 10 GB default | 4.587 / 2.415 / 1.410, $0.440 / $0.464 / $0.677 | 4.587 / 2.415 / 1.410, $0.4404 / $0.4638 / $0.6768 | same |
| SPEAK-ASR 10 GB pinned | 3.461, $1.662 | 3.461, $1.6616 | same |
| Cold starts, median / max (s): ours 24L 2/4/10 GB; SPEAK 2/4/10 GB | 13.9/111, 10.3/12, 8.9/11; 78.2/84, 41.3/48, 20.6/21 | 13.9/111.4, 10.3/12.0, 8.9/10.7; 78.2/83.8, 41.3/47.7, 20.6/20.9 | `kind == cold`, 5 per configuration |
| Burst, 20 requests at 4 GB | median 11.7 s, max 13.7 s, all cold | 11.69 / 13.73, 20 of 20 cold | `kind == burst-cold` |
| Cost ratio | 14–17 | 0.4404/0.0322 = 13.7; 0.6768/0.0404 = 16.8 | |
| M3 CPU, ours int8 (+ word model) 24L / 12L | 0.062 (0.063) / 0.043 (0.045) | 0.0615 (0.0632) / 0.0429 (0.0452), s.d. matches | speed_cpu.json, 5 totals each |
| M3 CPU, SPEAK fp32 / CT2 int8; kasunw fp32 / CT2 int8 | 0.907 / 1.527; 2.865 / 4.523 | same, from per-clip `t` | cpu_others.json |
| A4000, ours / SPEAK / kasunw | 0.003 / 0.223 ± 0.004 / 0.334 ± 0.016 | 0.0027 / 0.2228 ± 0.004 / 0.3337 ± 0.016 | speed_rep{1,2,3}.json |
| Qwen3 MLX | 0.162 | 0.1619 / 0.1614 / 0.1619 | speed_qwen_rep{1,2,3}.json |
| Whisper 448-token limit ≈ 23 s | 23 | 448 / 19.3 tokens per s = 23.2 | whisper_tokens.json |
| Known: x86 10 GB without word model, $/audio-h | (not in the paper) | 0.06548 from Duration, 0.06552 from Billed Duration, so 0.065 vs 0.066 | a rounding boundary; this row is not printed in the paper |

Billed Duration and Duration give the same RTF and cost to 3 decimals in every printed row, because AWS rounds billing up to the next 1 ms.

## Price check (item 4)

AWS public price list, `pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSLambda/current/ap-south-1/index.json`, published 2026-12-10:

- x86: $0.0000166667 per GB-s for the first 6 billion GB-s a month.
- Arm: $0.0000133334 per GB-s for the first 7.5 billion GB-s a month.
- Requests: $0.20 per million.

These are exactly the values in `lsumm.py` and in the caption of Table `tab:fulllambda`. Using the first price tier and ignoring the free tier is the right choice for a paper.

## Findings

### F1. The SPEAK-ASR Lambda baseline uses one runtime on one CPU type, so "less than a tenth" is not proven — **should fix (top priority)**

- **Where:** `discussion.tex` l.1 ("at less than a tenth of SPEAK-ASR's Lambda cost"), `conclusion.tex` l.1 ("less than a tenth of the Whisper baseline's cost"), `results.tex` l.30 ("costs 14–17 times as much").
- **Evidence:**
  - SPEAK-ASR ran on Lambda only as faster-whisper / CTranslate2 int8 on arm64 (`deploy/lambda_whisper/Dockerfile` hard-codes `python:3.12-arm64`). It was never run on x86 and never in PyTorch. Our model was run on both Arm and x86.
  - The authors' own M3 data show CT2 int8 on Arm is the *slower* Whisper path: 1.527 RTF against 0.907 for PyTorch fp32 (kasunw: 4.523 against 2.865). On x86, CTranslate2 int8 uses Intel MKL / oneDNN kernels, which are usually much faster than its aarch64 int8 path. That is exactly the setup that was not measured.
  - Break-even: SPEAK-ASR would need to run about 1.7x faster on x86 at 2 GB, or about 2.1x faster at 10 GB, for the ratio to fall below 10x after the 25% higher x86 price. If PyTorch fp32 at 10 GB ran 1.7x faster than CT2 int8, as it does on the M3, SPEAK would cost about $0.40 against our $0.040. That is right at 10x.
  - Like-for-like ratios on Arm (same memory, same thread policy):

    | Setting | 2 GB | 4 GB | 10 GB |
    |---|---|---|---|
    | Default threads | 13.4 | **9.1** | 13.7 |
    | Pinned threads | 13.7 | 15.5 | 41 |

    "Less than a tenth" fails in one matched cell (4 GB default: 0.4973 vs 0.0544). The 14–17 figure compares each system at its own best setting. That is a valid choice, but it should be stated where the claim is made.
  - Our x86 function at default threads against SPEAK-ASR's best Arm setting gives only 7–9.5x.
- **Suggested fix:** either (a) run SPEAK-ASR on x86 Lambda with CT2 int8, and with PyTorch fp32 at 4 and 10 GB, then report its cheapest setting; or (b) reword to "9–17 times cheaper than SPEAK-ASR's CTranslate2 int8 build on Arm Lambda (14–17 times with each system at its best thread setting)". Add one sentence saying the baseline runtime was not tuned beyond thread count.

### F2. "Faster than real time" is shown only for warm requests on short clips; payload, long-audio and memory limits are not discussed — **should fix**

- **Where:** `discussion.tex` l.1 and `conclusion.tex` l.1 ("runs faster than real time … on AWS Lambda").
- **Evidence:**
  - **Warm requests:** true for every configuration and every clip. The worst single clip has RTF 0.52 (x86 2 GB); 0 of about 5,400 warm requests ran slower than real time.
  - **Cold requests:** every cold request is slower than real time except the 12-layer model at 10 GB. The cold clip is 10.5 s long and its round trip takes 8.2–111 s for ours. The paper does say "a near-real-time service needs warm instances", which is honest. But the headline sentences carry no warm-only qualifier.
  - **Clip length:** clips are 5.4–15.4 s. `transcribe.py` cuts audio into pieces of up to 20 s, so the chunking path never ran on Lambda. Nothing longer than 15.4 s was measured on Lambda.
  - **Payload limit:** the request is base64 16-bit WAV, about 42.7 KB per second of audio (437.6 KB for 10.5 s). Lambda's 6 MB limit for synchronous calls therefore caps one request at about 2.3 minutes of audio. API Gateway in front (29 s default timeout, 10 MB) would cap it further, especially at 2 GB with a cold start.
  - **Memory ceiling:** the 2 GB 24-layer function runs at its limit. Max Memory Used reached 2048 MB with pinned threads, and 2031–2034 MB for many requests. At 4 and 10 GB the same model peaks at about 2.15–2.27 GB, on a 15 s clip. A 20 s piece, or a wider beam, could run out of memory at 2 GB. SPEAK-ASR at 2 GB is also at 2036 MB.
- **Suggested fix:** write "faster than real time for warm requests on clips of up to 15 s". Add one sentence on the 6 MB payload limit (about 2.3 min of WAV; send FLAC or Opus, or upload to S3, for longer audio). Note that the 24-layer model needs more than 2 GB for headroom, or test a 20 s piece at 2 GB.

### F3. The cold-start comparison mostly measures inference speed, not start-up time — **should fix**

- **Where:** `results.tex` l.30 ("Cold starts … take 9–14 s for ours and 21–78 s for SPEAK-ASR"), and the Cold column of Table `tab:deploy`.
- **Evidence:** I split the cold round trip into start-up (the handler's `wait_ms`: model load plus warm-up) and recognition (`asr_ms`):

  | Memory | Ours 24L: start-up + recognition | SPEAK-ASR: start-up + recognition |
  |---|---|---|
  | 2 GB | 8 s + 3.6 s | 22–28 s + 49 s |
  | 10 GB | 6.5 s + 1.1 s | 6.3 s + 13.5 s |

  At 10 GB the start-up overhead is the same for both systems. The gap is almost all per-clip decoding, which the warm columns already show.

  Also:
  - SPEAK-ASR's warm-up runs a full 30 s encoder window, while ours runs 1 s of noise.
  - `warmup_ms` is missing from the final SPEAK-ASR cold-start rows. `paper/reviews.md` l.101 explains why (a bug, fixed after those rows).
  - The Cold column takes default-thread functions, while the RTF and $ columns in the same row are pinned, so the two kinds of setting are mixed in one row.
- **Suggested fix:** report start-up overhead separately (for example "model ready after 6–9 s for ours and 6–28 s for SPEAK-ASR"). Say in the caption that cold starts were taken at default threads.

### F4. Cost per audio hour leaves out keep-warm, cold-start and long-audio effects — **minor**

- **Where:** caption of Table `tab:fulllambda`, and `results.tex` l.30.
- **Evidence:**
  - $/audio-h counts warm duration only. The paper itself says a near-real-time service needs warm instances. Provisioned concurrency in ap-south-1 (Arm) costs $0.0000035988 per GB-s, so keeping one 10 GB instance warm costs about $0.13 per hour, about $93 a month. That is more than three audio-hours of our compute per wall-clock hour.
  - Cold requests are billed too: 8–110 s for ours, 20–83 s for SPEAK-ASR.
  - For SPEAK-ASR, 5–15 s clips are close to the worst case: Whisper always encodes a 30 s window. From SPEAK-ASR's start-up times, the encoder takes about 5–20 s of its 14–46 s per clip. Long-form audio could cut SPEAK-ASR's cost per audio hour by roughly 20%. That would not change the conclusion, but "per audio hour" really means "per audio hour sent as about 10 s requests".
- **Suggested fix:** one sentence: "costs are warm compute for about 10 s requests; they exclude provisioned concurrency, cold starts, API Gateway and storage."

### F5. Wording and bookkeeping — **minor**

- The caption says "the 82 SiWild clips" and "Lambda-billed duration". In fact:
  - the first request of each pass after a configuration change is dropped as `cold-in-pass`, so most passes have 81 clips (x86 10 GB has 82);
  - `lsumm.py` sums `duration_ms`, not `billed_ms`. The difference does not change any printed number.
- "About 1.2 s of network": median round trip minus Duration is 0.6 s (12L), 0.76 s (24L), 0.89 s (SPEAK-ASR) and 1.31 s (x86). The means are 1.1–2.2 s. Suggest "0.6–1.3 s (median)".
- `results.tex` gives "9–14 s for ours": that covers the 24-layer model on Arm only. Medians for x86 are 12.8–19.6 s, and for the 12-layer model 7.4–10.6 s.
- The client clock is not reliable: 2 of 10,770 records have a round trip shorter than the server Duration. Row 5540, SPEAK-ASR: round trip 19.6 s against Duration 40.7 s. This is probably the Mac sleeping during the call: `perf_counter` stops while macOS sleeps. Only the round-trip column is affected. Suggest a note, or drop those rows from the round-trip medians.
- x86 was run only at default threads, and only one pass at 10 GB, so Arm and x86 are not compared like for like. The paper makes no Arm-vs-x86 claim, so this is minor; say so in the caption.
- `redo_speak_cold.sh` rewrites `lambda.jsonl` in place to relabel rows. Only labels change and the rows are kept, but this conflicts with the README's "append-only" rule.

### F6. Cherry-picking check (item 5) — **no material problem**

- **"Best" setting:** picked after the runs, by pooled RTF, for each system and memory size. This favours each system equally. For SPEAK-ASR it picks default threads at 10 GB, where pinning made it 2.5x slower. Both settings are shown in the full table.
- **Slow passes:** our 10 GB pinned 2x-slow passes are kept in the mean. Without them, our RTF would be 0.068, so keeping them works against us.
- **Excluded runs:** the superseded SPEAK-ASR cold starts (warm-up runaway of about 35 s) were excluded with a stated reason and re-measured. They are kept in the log.
- **Mean vs median:** RTF is total time over total audio (a mean). Median and p90 per clip are also given. No best-of-N.
- **One thing a reviewer might raise:** for SPEAK-ASR at 10 GB, pinning to 5 threads cut speed by 2.5x. That is implausible from thread count alone. The SPEAK-ASR handler cannot turn off OpenMP busy-waiting, while ours turned spinning off (`ORT_SPIN=0`). This hurts only SPEAK-ASR's pinned row, which is not the reported one.

### F7. Laptop and GPU comparisons — **minor**

- M3 numbers are correct. The deploy table shows SPEAK-ASR in fp32 on the M3, its faster path, which is fair.
- Whisper on the M3 was not run through MLX or whisper.cpp on the M3's GPU, although Qwen3 was. On the A4000, SPEAK-ASR ran in unbatched HF Transformers fp16. CTranslate2 or batched inference would probably be several times faster. The paper makes no GPU cost claim, so this only matters if "0.003 against 0.223" is read as a deployment comparison.
- Our GPU row is greedy without the word model; the table labels it as such.

## What I could not check

- Whether SPEAK-ASR is faster on x86 Lambda or in PyTorch on Lambda (F1). This needs AWS runs, which were out of scope.
- That the images deployed for each run match the current `handler.py` and `Dockerfile` files. The SPEAK-ASR handler changed after its cold-start re-run (`warmup_ms` is missing). The ECR image digests are not in the logs.
- AWS-side causes of the 2x-slow 10 GB passes (attributed to the host, but not proven).
- Behaviour on audio longer than 15.4 s, on the 20 s chunking path, and under sustained concurrency beyond the single burst of 20.
- Mac CPU speed environment beyond `speed_cpu.json` metadata (ONNX Runtime 1.32.0, 8 cores). I did not re-time anything.
