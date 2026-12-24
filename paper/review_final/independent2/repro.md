# Independent reproducibility review: SiWild / compact Sinhala CTC recogniser

Reviewer: independent agent, working from a fresh public clone. Date: 2026-12-24.
Clone: `git clone https://github.com/shanaka95/sinhala-stt` (public; HTTPS worked without credentials), HEAD `a488afe`, in `/private/tmp/claude-502/s/782359260099/scratchpad/repro_clone`.
I edited no code and did not touch the original project folders, apart from writing this file.

## Verdict

**The analysis reproduces exactly. Nothing blocks it. Several things should be fixed before submission.**

- `analyze.py` + `make_tables.py`, run as the README says, regenerate `eval/results/summary.json`, `summary.md` and all 18 `paper/tables/*.tex` (3,064 keys in `numbers.tex`) **byte for byte**. `git status` after the run was empty.
- The paper sources in the clone are byte-identical to the local `sinhala-stt/paper` sources. Rebuilding `main.pdf` with `tectonic` gives the same size (130,993 bytes) and identical extracted text, so the PDF is current.
- My own scorer reproduces every number I recomputed to the printed precision. It shares no code with the repo: it has its own normaliser, a pure-Python edit distance and a different bootstrap RNG.
- The main problems are about the data and the wording, not the arithmetic. Two SiWild "Sinhala speech" clips are English songs, and one of their references is wrong. One Holm-significance claim depends on the bootstrap seed. The README, the HF dataset card and the paper's test-set count contain factual slips.

## How I ran it
```
cd eval && uv run -q --with cmudict --with rapidfuzz --with numpy python analyze.py   # 49 s on M3
python3 make_tables.py                                                               # "3064 keys"
git status --short   # -> empty: summary.json, summary.md, tables/*.tex, numbers.tex unchanged
```
I also ran `deploy/lambda/lsumm.py` (raw `lambda.jsonl` -> `lambda_summary.json`) and `eval/validate_claims.py`, the author's raw-log checker. Results are in M5 and M6 below. My scripts:
- `/private/tmp/claude-502/s/782359260099/scratchpad/mine/recompute.py`: independent recomputation
- `/private/tmp/claude-502/s/782359260099/scratchpad/mine/songs.py`: effect of the two song clips
- `/private/tmp/claude-502/s/782359260099/scratchpad/mine/seeds.py`: sensitivity of the bootstrap p-value to the seed

## Step 3: diff of regenerated vs committed outputs

| File | Result |
|---|---|
| `eval/results/summary.json` | identical |
| `eval/results/summary.md` | identical |
| `paper/tables/numbers.tex` (3,064 keys) | identical |
| other 17 `paper/tables/*.tex` | identical |
| `eval/results/speed/lambda_summary.json` (via `lsumm.py`, not in README steps) | 234 lines differ, all in the 15th–16th significant digit (max relative difference 6e-14); no printed number changes (M5) |

## Findings

### Should fix

**F1. Two SiWild test clips are English songs, not Sinhala speech, and one reference is wrong.** Severity: should fix. This is substantive.

- `eval/ytnoisy/adjudicated.json` and HF `siwild.jsonl`, clip `Y9wLKbgyP8A_00924` (genre "city walk", `level_range_db` 6.5, the lowest of all 82 clips):
  - Reference: "receiver king letter every odd prepare room i have not nature sing".
  - These are the lyrics of the carol "Joy to the World" ("Let earth receive her King; let every heart prepare Him room, and heaven and nature sing"), misheard.
  - The reference is the SPEAK-ASR draft with one word changed (draft: "...every odd recovery room...").
  - The base model's output ("receive her king let every hard prepare himro at heavennan nature sing") is closer to the true words than the reference is.
- Clip `CuM9s0HUQpI_00272`: the reference is "happy birthday to you." It was accepted in pass 1 exactly as SPEAK-ASR drafted it (`verified.json` status `correct`; it is one of the paper's "3 accepted as drafted").
  - SPEAK-ASR scores 0.0% on it, ours 95%.
  - It is the only clip from its video, and the other 15 candidates from that video were rejected, most for music.
- Expected: the paper says SiWild is Sinhala speech, that clips with music over speech were rejected (46 of 48 rejections), and that 34 clips are code-switched.
- Got:
  - Both clips are counted as code-switched Sinhala (they are among the 34 EN clips and the 118 EN tokens).
  - One of SPEAK-ASR's "six of seven" video wins (`vsign:speak` = 6/7, p = 0.125) is this single 21-letter song line, drafted by SPEAK-ASR itself.
- Effect, recomputed with my scorer (`songs.py`):

| System | SiWild 82 clips | without the 2 song clips |
|---|---|---|
| Ours + WM | 11.70 | 11.04 |
| Ours greedy | 12.61 | 11.96 |
| SPEAK-ASR | 8.84 | 8.86 |
| janiduchamika + WM | 18.45 | 17.78 |
| base | 23.55 | 23.35 |
| SPEAK − ours+WM | −2.86 | −2.18 (CI −3.85, −0.58; raw p ≈ 0.007) |

- The two clips hold 87 of 10,249 reference letters, yet they account for about a quarter of SPEAK-ASR's lead.
- Suggested fix: drop or relabel both clips, correct the carol reference, and re-run. At minimum, state in the paper that 2 clips are sung English, and report SiWild with and without them.

**F2. One Holm-corrected significance claim depends on the bootstrap seed.** Severity: should fix.

- Location: `body.tex` (Metrics paragraph): "Holm correction keeps … SPEAK-ASR's per-clip lead significant (adjusted p ≤ \R{holm:adj:boot:SPEAK-ASR/...:siwild})". The key value is 0.047.
- The raw p is 0.001, which is 10 of 10,000 resamples. The Holm factor at that rank is 47.
- I re-ran the same paired clip bootstrap with seeds 1–10:
  - Raw p: 0.0010, 0.0016, 0.0010, 0.0018, 0.0012, 0.0020, 0.0010, 0.0010, 0.0010, 0.0020.
  - Times 47, that is above 0.05 for 5 of the 10 seeds (0.056–0.094).
- Without the two song clips (F1), the raw p is about 0.0066. That gives a Holm-adjusted p of at least 0.24 (36 hypotheses remain at that rank), so the claim would not hold at all.
- All the other "survives Holm" claims sit at the bootstrap floor (p = 1e-4, adjusted 0.02) and are robust.
- Suggested fix: use 100k or more resamples, or say "borderline (adjusted p ≈ 0.05)".

**F3. "Eight test sets" / "seven other test sets" counts SA-B clean as a separate set.** Severity: should fix.

- Locations: `abstract.tex` ("use it with seven other test sets"), `body.tex` intro bullet ("on eight test sets"), `results.tex` ("CER on all eight sets"), `conclusion.tex` ("on eight test sets").
- Expected: the distinct sets are SiWild, Bank, SVAB, SA-B, YouTube, CS and Omni. That is 7, which `tables/sets.tex` itself lists.
- Got: 8 or "seven other". SA-B clean is a 7,810-clip subset of SA-B, not a test set.
- Suggested wording: "six other test sets" / "seven test sets".

**F4. README facts that are wrong or out of date.** Severity: should fix.

- `README.md` line 5: "82 clips from 9 YouTube videos". The paper, HF card and data all say **7** (`video_info.json` lists 9 searched videos; 2 gave no kept clip).
- `README.md` Licences: "SiWild: see `siwild/README.md`". **There is no `siwild/` folder** in the repo. The licence is on the HF dataset card.
- `README.md` Contents: `code/stage2/` lists `noisebank.py`. It is **not there**; it is only in `code/data_and_lm/`.
- `README.md`: "Paper: `paper/main.tex` (6 pages)". The committed `main.pdf` is 11 pages, because `\appendixtrue` is set. The 6-page SCSE copy needs `\appendixfalse`, and the README does not say so.

**F5. The HF dataset card contradicts itself and the paper.** Severity: should fix.

- Source: https://huggingface.co/datasets/shanaka95/SiWild README.
- The intro says "32 of them mix in English words". The table says "1,691 words" and "Clips with English words: 32 (115 English word tokens)".
- Further down, the same card says "34 clips contain English words, 17 of them from one career talk" and "lists the 118 Latin-script tokens". The paper (`siwild_stats`) and the card's own data (`has_english` = true for 34 rows; 1,690 words by the paper's normaliser) agree with 34 / 118 / 1,690.
- The header numbers look like an older version. Everything else I checked on the card matches the repo:
  - all 82 references in `siwild.jsonl` equal `adjudicated.json` (0 mismatches);
  - `siwild_latin_tokens.tsv` is byte-identical;
  - 65 audio files plus `audio/metadata.jsonl`; 17 news clips without audio;
  - 130 candidates; pass-1 3/79/48; 46 music + 2 unclear rejections.

**F6. "The word model helps everywhere" is false for Omni.** Severity: should fix (wording).

- Location: `results.tex`, §Component contributions.
- Expected, if true: the word model never hurts.
- Got: on Omni, ours greedy scores 8.5 and ours + WM 9.6 (`pub:own-t2:omni` 8.54, `pub:own-t2+LM:omni` 9.63). Table I bolds the greedy result.
- The claim does hold on SiWild, Bank, SVAB, SA-B, YouTube and CS. Suggested fix: say "on every set but Omni".

**F7. The babble claim is wider than the data.** Severity: should fix (wording).

- Location: `results.tex`, §Held-out noise: "In babble, the hardest condition, ours has the lowest error of the systems run under noise".
- From `summary.json` `curve`, bank babble, ours+WM vs TriLinSL+WM:

| SNR | ours+WM | TriLinSL+WM |
|---|---|---|
| 20 dB | 4.9 | 4.2 |
| 10 dB | 7.1 | 6.7 |
| 5 dB | 11.9 | 12.5 (n.s.) |
| 0 dB | 32.1 | 38.0 |

- Ours leads only at 5 and 0 dB, and significantly only at 0 dB. The abstract states this correctly. Suggested fix: "at 0 dB babble".

**F8. The README cannot take a stranger from audio to per-clip outputs.** Severity: should fix.

What the README does give:
- The SiWild HF link.
- The model HF link and a quick start.
- The exact analysis commands. These are enough to rebuild every table from the saved per-clip outputs; I confirmed this.

What is missing for anyone who wants to re-run the systems:
- No commands for `code/server_eval/bench.py`, `bench_lm.py`, `eval/eval_lm.py` or `eval/qwen/run_qwen.py`. The Contents table names them but does not say how to run them.
- No list of the **test** data with IDs: Bank `IshanSuga/sinhala-bank-speech`, SVAB `Pathumi/svab`, SA-B, the SPEAK-ASR YouTube test split, CS, Omni. The README only lists training data. The Bank and SVAB IDs appear only on the HF SiWild card.
- No note that SiWild audio covers 65 of 82 clips, and that the 17 news clips must be cut from YouTube `7-W6OEWwie0` using `start_s`/`end_s`. This is explained only on the HF card.
- Nothing about the noise-curve mixtures. The recipe (`noise_curve/make_curve.py`, held-out MUSAN split) is only on the HF card.
- `uv` is required but not mentioned.

Nothing needed for the paper's tables is missing from the repo.

### Minor

- **M1.** `results.tex`: "Across three stage-2 seeds no set's s.d. exceeds \R{seeds:lm:svab:sd} points" (0.5). The actual SVAB s.d. with WM is 0.53 (8.80, 9.34, 8.27). Say "about 0.5".
- **M2.** `results.tex`: "the real-noise module alone changes nothing on SiWild … or the clean sets". On Bank it is +0.48 [0.00, 0.97], p = 0.052, borderline worse. Softer wording would be better.
- **M3.** `results.tex`: "Cutting audio … raises our SiWild CER from \R{seg:20:siwild:lm} to \R{seg:5:siwild:lm}%" (11.4 → 12.3). The 11.4 is the int8 CPU build, while the main SiWild number for ours is 11.7 (fp16). The table caption says int8; the sentence does not.
- **M4.** Differences are computed from unrounded values, so a reader's arithmetic on the rounded numbers is off by 0.1. Examples: "23.6 → 12.6 (−10.9 points)" (exact −10.94); babble "32.1 vs 38.0 (+6.0)" (exact 32.06 / 38.05, +5.99). Acceptable, but expect a reviewer to ask.
- **M5.** Re-running `deploy/lambda/lsumm.py` changes `lambda_summary.json` only in the last floating-point digits (summation order). No table or key changes. Not part of the README steps.
- **M6.** `eval/validate_claims.py` crashes in a fresh clone at check V7: it needs `../latest/chars.json`, which comes only from the HF model download. Before the crash it reports 761 checks with 1 FAIL ("sinhala-stt-24-x86|10240 $/audio-h (billed): 0.066 vs 0.065"). The same FAIL is in the committed `results/validation*.json`, so it is known but not resolved. It affects only an appendix row.
- **M7.** Three definitions of "English word" are in use:
  - 118: tokens with any Latin letter (§3, `siwild_stats:en_tokens`);
  - 116: two or more Latin letters (EN recall, Table cs);
  - 114 English and 1,561 Sinhala words in `results/speed/whisper_tokens.json` (1,675, not 1,690).
  Each is internally consistent, but a sentence would help.
- **M8.** The comment in `results.tex` line 1 contains `\R{key}`. It is harmless (a comment), but grep-based key checks flag it.
- **M9.** "2.4 times the parameters", "11 public recognisers" and "12-layer model costs 2.5–3.7 points" are typed by hand, not macros. All three check out: 763.9 / 315.6 = 2.42; 11 systems; 12-layer costs +2.53 to +3.74.

## Step 4: traced numbers

All "key" values are from `paper/tables/numbers.tex`, which is identical after regeneration. "Recomputed" means my independent script gave the same value at the printed precision.

| # | PDF text (section) | Key | Value | Raw source | Recomputed |
|---|---|---|---|---|---|
| 1 | Abstract, base SiWild CER | `main:hf-audio/omniasr-ctc-300m-v2:siwild:cer` | 23.6 | `results/results_siwild.json` | yes, 23.55 |
| 2 | Abstract, ours+WM SiWild | `main:own-t2+LM:siwild:cer` | 11.7 | `results/results_lm_siwild.json` | yes, 11.70 |
| 3 | Abstract, SPEAK-ASR SiWild | `main:SPEAK-ASR/...:siwild:cer` | 8.8 | `results_siwild.json` | yes, 8.84 |
| 4 | Abstract, EN clips | `siwild_stats:en_clips` / `enssplit:n_en` | 34 | `ytnoisy/adjudicated.json` | yes, 34 |
| 5 | Abstract, no-EN clips | `enssplit:n_noen` | 48 | same | yes, 48 |
| 6 | Abstract, ours+WM on EN clips | `enssplit:cer:own-t2+LM:en` | 15.4 | `results_lm_siwild.json` | yes, 15.37 |
| 7 | Abstract, CTC-1B on EN clips | `enssplit:cer:hf-audio/omniasr-ctc-1b-v2:en` | 29.9 | `results_siwild.json` | yes, 29.90 |
| 8 | Abstract, janidu+WM / ours no-EN | `enssplit:cer:janiduchamika+LM:noen`, `...own-t2+LM:noen` | 8.9 / 9.0 | `results_lm_siwild.json` | yes, 8.88 / 8.98 |
| 9 | Abstract, 0 dB babble ours / TriLinSL | `curve:own-t2+LM:bank:babble0:m`, `curve:TriLinSL+LM:...` | 32.1 / 38.0 | `results_lm_curve.json` + `curve_manifest.jsonl` | yes, 32.06 / 38.05 |
| 10 | Abstract, int8 within | `int8lm_maxd` | 0.3 | `local_int8_*.json` vs `results_lm_*.json` | from summary (0.29) |
| 11 | §3 pass-2 changed | `adj:changed` / `adj:n` | 6 / 82 | `manifest.jsonl` vs `adjudicated.json` | yes |
| 12 | §3 letters changed | `adj:letters` | 0.2 | same | yes, 0.18 |
| 13 | §3 words | `siwild_stats:words` | 1,690 | `adjudicated.json` | yes |
| 14 | §3 EN tokens | `siwild_stats:en_tokens` | 118 | same | yes |
| 15 | §3 career clips | `en_career_clips` | 17 | same | from summary; also on HF card |
| 16 | Results, ours greedy | `main:own-t2:siwild:cer` | 12.6 | `results_siwild.json` | yes, 12.61 |
| 17 | Results, fine-tuning gain, video CI | `ablation:ft:siwild:d`, `vboot:ft:lo/hi` | −10.9 [−18.2, −5.2] | same | yes, −10.95 [−18.3, −5.21] |
| 18 | Results, CTC-1B / Qwen3 SiWild | `main:...ctc-1b-v2:siwild:cer`, `main:qwen3-si-8bit:siwild:cer` | 19.8 / 18.8 | `results_siwild.json`, `qwen_both.json` | yes, 19.85 / 18.75 |
| 19 | Results, janidu+WM on EN clips | `enssplit:cer:janiduchamika+LM:en` | 31.4 | `results_lm_siwild.json` | yes, 31.39 |
| 20 | Results, no-EN bootstrap p | `enssplit:boot_janidu_noen:p` | 0.927 | same | yes, −0.10 [−1.77, 1.52] p = 0.94 (different RNG) |
| 21 | Results, base → ours no-EN | `enssplit:cer:...300m-v2:noen`, `...own-t2:noen` | 15.3 → 10.4 | `results_siwild.json` | yes, 15.29 / 10.37 |
| 22 | Results, SPEAK − ours, video CI | `boot:SPEAK...:siwild:d`, `vboot:speak:lo/hi` | −2.9 [−5.5, −1.2] | `results_siwild.json`, `results_lm_siwild.json` | yes, −2.86 [−5.54, −1.21] |
| 23 | Results, six of seven videos | `vsign:speak:p` | 0.125 | same | yes, 6/7, p = 0.125 |
| 24 | Results, Bank janidu+WM vs ours | `main:janiduchamika+LM:bank:cer`, `main:own-t2+LM:bank:cer`, `boot:janiduchamika+LM:bank:p` | 3.2 / 4.3, p = 0.005 | `results_lm_indep.json` | yes, 3.24 / 4.27, p = 0.008 (MC noise) |
| 25 | Results, SVAB ours / Qwen p | `main:own-t2+LM:svab:cer`, `boot:qwen3-si-8bit:svab:p` | 8.8, 0.108 | `results_lm_indep.json`, `qwen_both.json` | value from summary |
| 26 | Results, 0 dB babble bootstrap | `babble_boot:0:tri:d/lo/hi` | +6.0 [+4.6, +7.4] | `results_lm_curve.json` | yes, +5.99 [+4.57, +7.40] |
| 27 | Results, 0 dB noise TriLinSL vs ours | `curve:TriLinSL+LM:bank:noise0:m`, `curve:own-t2+LM:bank:noise0:m` | 8.7 / 10.4 | `results_lm_curve.json` | from summary |
| 28 | Results, stage-2 decomposition | `ablation:stage2/realnoise/s2data:siwild:d` | −2.9 / +0.3 / −3.2 | `results_siwild.json`, `results_seeds.json` | consistent (−3.2 + 0.3 = −2.9) |
| 29 | Results, babble 0 dB stage 1 / no-noise / t2 | `curve:own-teacher24/own-nonoise/own-t2:bank:babble0:m` | 72.1 / 63.4 / 36.1 | `results_curve.json` | from summary |
| 30 | Results, draft bias | `adj:p1:SPEAK...`, `adj:p1:own-t2+LM` | 8.7 / 11.7 | `ytnoisy/manifest.jsonl` (pass 1) | yes, 8.71 / 11.72 |
| 31 | Results, script-blind | `skel:SPEAK...:siwild/svab`, `skel:own-t2+LM:...` | 6.6 / 7.9, 4.6 / 6.5 | per-clip files + `norm.skel` | from summary |
| 32 | Results, Lambda 10 GB | `lambda:sinhala-stt-24:10240:best:med/p90/cost` | 0.8 / 1.5 / 0.040 | `speed/lambda_summary.json` (t5s0) | yes, 0.76 / 1.50 / 0.0404 (cost recomputed from RTF × GB-s price + request fee) |
| 33 | Results / Discussion, cost ratio | `lambda:costratio` | 14--17 | same | yes, 0.4404 / 0.0322 = 13.7; 0.6768 / 0.0404 = 16.75 |
| 34 | Results, 4 GB pinning | `lambda:sinhala-stt-24:4096:rtf` / `:pin:rtf` | 0.28 / 0.16 | same | yes, 0.283 / 0.155 |
| 35 | Results, cold starts | `lambda:...:cold` | 9–14 s, 21–78 s | same | yes, 8.9 / 13.9 / 20.6 / 78.2 |
| 36 | Results, Whisper tokens | `wtok:tokens_per_sinhala_word`, `wtok:seconds_to_448` | 10.4, 23 | `speed/whisper_tokens.json` | arithmetic yes (448 / 19.3 = 23.2); tokenisation not re-run |
| 37 | Discussion, SPEAK lead | `boot:SPEAK...:siwild:ad` | 2.9 | as #22 | yes |
| 38 | Body, Holm m / adj | `holm:m`, `holm:adj:...` | 200 / 0.047 | summary | value reproduces; see F2 |

All 117 distinct `\R{}` keys used in abstract, body, results, discussion and conclusion resolve. The only "missing" one is the literal `key` inside a LaTeX comment (M8).

Other checks:
- §3 statistics: 5.4–15.4 s, mean 10.4 s, 14.2 min; 65 CC BY + 17 news clips; pass 1 3/79/48 with 46 music. All match HF `siwild.jsonl` and `ytnoisy/verified.json`.
- Determinism: 82/82 identical clips on the GPU rerun.

## Step 5: can a stranger get the data and models?

- **SiWild:** the README links https://huggingface.co/datasets/shanaka95/SiWild. The dataset is public and not gated (checked via the HF API). It has 65 WAVs, `siwild.jsonl` (130 candidates, references identical to the repo), the Latin-token list and the noise-curve recipe. References are also in the repo (`eval/ytnoisy/adjudicated.json`), so the analysis needs no download.
- **Models:** the README links https://huggingface.co/shanaka95/sinhala-stt, which is public. It has 24-layer int8 ONNX, 12-layer int8 ONNX, the LM and PyTorch weights for 24 and 12 layers. `SHA256SUMS` matches the repo, but it does not cover `pytorch12/model.safetensors`. I did not download the weights.
- **Main table from saved outputs:** nothing is missing. Every hypothesis file and manifest `analyze.py` reads is in the clone.
- **Main table from audio:** possible in principle (scripts, environment and model are all published), but the README gives no commands or test-data IDs (F8). The 17 news clips must be cut from YouTube.

## What I could not check

- Model inference. I had no GPU and did not download the 1+ GB weights or run `transcribe.py`, `bench.py` or `eval_lm.py`. Per-clip hypotheses are taken as given; I checked only that they are scored correctly and consistently.
- Speed, RTF and Lambda measurements themselves. I checked only the arithmetic from the timing files, and that `lsumm.py` rebuilds the summary from the raw log.
- Training runs, the training-data hours, and the claim that no SiWild video is in any training list.
- Whisper token counts (`whisper_tokens.py` needs the tokenizer).
- I did not listen to any audio. F1 rests on the transcripts, the SPEAK-ASR drafts, the genre and level metadata, and how closely the reference matches the "Joy to the World" lyrics. The author should confirm by listening.
- The local copy `/Users/s.samarakoon/Desktop/Serrala/Projects/sinhala-stt-release`. I used only the public clone.
