# Remaining limitations

What the evidence behind the paper does not settle, in order of how much it could change a conclusion. Every number the paper prints is generated from `eval/results/` by `eval/make_tables.py`.

## Test data
- **SiWild is small and has one annotator.** 82 clips from seven videos. Confidence intervals resample whole videos and are wide (Table I and the supplement). With no second annotator there is no agreement figure.
- **Annotator and drafting bias.** The annotator built one of the compared systems (ours). Pass-1 transcripts began as SPEAK-ASR drafts. Scoring against the blind pass-2 references moved each system by about a tenth of a point, far less than SPEAK-ASR's lead. Anchoring shared by both passes can only be ruled out by an independent annotator.
- **The other own sets are tiny.** Bank is one speaker, and SVAB is synthetic speech in one voice.
- **Held-out noise is held-out files of familiar types.** No system trained on these noise files, but babble, music and noise are types the training mixed in. Robustness to unseen noise types is not tested.

## Training and comparison
- **Partial distillation from a compared system.** Stage 2 uses 3.4 h of podcast labels from SPEAK-ASR and keeps clips that stage 1 already agrees with. Part of our gain over the base model may come from SPEAK-ASR's knowledge.
- **Training variance.** Stage 2 was trained with three seeds; across them, no set's standard deviation exceeds 0.5 points. Stage 1 was trained once. Stage-2 training took 5.5 h on one RTX A4000 (the seed repeats 5.0–7.2 h). The stage-1 training log was overwritten when the run was resumed, so its training time is not reported.
- **Overlap with baselines' training data.** Several baselines do not disclose their training data, so "no known overlap" with our test sets is not proof of none. SPEAK-ASR trained on 7,473 SA-B utterances, so it is not blind on SA-B.
- **Code-switching.** Our lead on code-switched speech is mostly the spelling convention (English words written in Latin script, as in our references). With script-blind scoring, SPEAK-ASR is ahead of ours on SiWild and SVAB.
- **Not the most accurate system.** SPEAK-ASR's Whisper-medium is more accurate on SiWild. With our word model, TriLinSL is more accurate in noise and music on bank speech. Qwen3-ASR and TriLinSL are more accurate on SA-B.
- **The real-noise module only helps in heavy noise.** Alone it changes nothing measurable on SiWild or the clean sets.

## Speed and deployment
- **Hardware coverage.** CPU timing is on one Apple M3 laptop. GPU timing is on one RTX A4000 at batch size 1. Lambda timing is in one region (ap-south-1), at December 2026 on-demand prices.
- **Lambda thread settings matter.** Below 10 GB, Lambda shows more cores than its CPU quota. ONNX Runtime's default, one spinning thread per visible core, then runs slower and varies from run to run. The appendix reports both settings for every system and memory size. The deployment table shows each system at its own faster setting, because no single rule is fair to both: pinning halves our 4 GB RTF (0.28 to 0.16) but makes SPEAK-ASR 2.5 times slower at 10 GB (1.41 to 3.46). At 10 GB, one pinned pass in five for each of our models ran about twice as slow from its first clip to its last. Each pass runs in one Lambda environment, so this is most likely the host, but we did not prove it. Those passes stay in the means: the 24-layer 10 GB RTF is 0.084 with them and 0.068 without. Lambda timings are 3–5 passes per setting from one region (ap-south-1) over two days, so absolute costs may move by a few tens of percent; the 14–17x cost gap is far larger than that.
- **int8 CPU output depends on the runtime.** The same int8 model and audio gave different text on 5–20 clips per test set between ONNX Runtime environments, CPU types and thread counts, though each environment repeats itself exactly. SiWild CER with the word model ranged 11.4–11.7% across the Mac reruns and Lambda (Arm and x86, 2–10 GB). The paper uses the Mac rerun of 24 Dec 2026, whose environment is recorded (ONNX Runtime 1.32.0); the earlier run is kept in `eval/results/superseded/`. Differences under about 0.3 points between CPU builds should not be read as real.
- **Live use costs accuracy.** Cutting audio at pauses into segments of at most 5 s, as a live service would, raises SiWild CER from 11.4% to 12.3% with the word model, and to 14.1% at 3 s (appendix table). Streaming or overlapping segments were not tried.
- **Cold starts.** Cold starts take 9–14 s for ours and 21–78 s for SPEAK-ASR (medians). The first start after deploying a new image took up to 111 s. A near-real-time service needs warm (provisioned) instances, which add cost not included in the per-hour figures.
- **Client round trips** were measured from Germany to ap-south-1, so they include about 1.2 s of network time.

## Release
- **Licence.** The weights are for research use only (CC BY-NC), because part of the stage-2 data carries that licence.
