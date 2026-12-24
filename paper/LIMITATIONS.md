# Remaining limitations

What the evidence behind the paper does not settle, in order of how much it could change a conclusion. Every number the paper prints is generated from `eval/results/` by `eval/make_tables.py`.

## Test data
- **SiWild is small and has one annotator.** 82 clips from seven videos. Confidence intervals resample whole videos and are wide (Table I and the supplement). With no second annotator there is no agreement figure.
- **Annotator and drafting bias.** The annotator built one of the compared systems (ours). Pass-1 transcripts began as SPEAK-ASR drafts. Scoring against the blind pass-2 references moved each system by about a tenth of a point, far less than SPEAK-ASR's lead. Anchoring shared by both passes can only be ruled out by an independent annotator.
- **The other own sets are tiny.** Bank is one speaker, and SVAB is synthetic speech in one voice.
- **Held-out noise is held-out files of familiar types.** No system trained on these noise files, but babble, music and noise are types the training mixed in. Robustness to unseen noise types is not tested.

## Training and comparison
- **Partial distillation from a compared system.** Stage 2 uses 3.4 h of podcast labels from SPEAK-ASR and keeps clips that stage 1 already agrees with. Part of our gain over the base model may come from SPEAK-ASR's knowledge.
- **Training variance.** Stage 2 was trained with three seeds; across them, no set's standard deviation exceeds 0.5 points. Stage 1 was trained once.
- **Overlap with baselines' training data.** Several baselines do not disclose their training data, so "no known overlap" with our test sets is not proof of none. SPEAK-ASR trained on 7,473 SA-B utterances, so it is not blind on SA-B.
- **Code-switching.** Our lead on code-switched speech is mostly the spelling convention (English words written in Latin script, as in our references). With script-blind scoring, SPEAK-ASR is ahead of ours on SiWild and SVAB.
- **Not the most accurate system.** SPEAK-ASR's Whisper-medium is more accurate on SiWild. With our word model, TriLinSL is more accurate in noise and music on bank speech. Qwen3-ASR and TriLinSL are more accurate on SA-B.
- **The real-noise module only helps in heavy noise.** Alone it changes nothing measurable on SiWild or the clean sets.

## Speed and deployment
- **Hardware coverage.** CPU timing is on one Apple M3 laptop. GPU timing is on one RTX A4000 at batch size 1. Lambda timing is in one region (ap-south-1), at December 2026 on-demand prices.
- **Lambda thread settings matter.** Below 10 GB, Lambda shows more cores than its CPU quota. ONNX Runtime's default, one spinning thread per visible core, then runs slower and varies from run to run. The paper reports both the defaults and threads pinned to the vCPU quota, for both systems. LAMBDA-ENV-NOTE
- **Cold starts.** Cold starts take 9–14 s for ours and 21–78 s for SPEAK-ASR (medians). The first start after deploying a new image took up to 111 s. A near-real-time service needs warm (provisioned) instances, which add cost not included in the per-hour figures.
- **Client round trips** were measured from Germany to ap-south-1, so they include about 1.2 s of network time.

## Release
- **Licence.** The weights are for research use only (CC BY-NC), because part of the stage-2 data carries that licence.
