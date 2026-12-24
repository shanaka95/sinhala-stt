# Remaining limitations

What the evidence behind the paper does not settle, in order of how much it could change a conclusion. Every number the paper prints is generated from `eval/results/` by `eval/make_tables.py`.

## Test data
- **SiWild is small and has one annotator.** 82 clips from seven videos. Confidence intervals resample whole videos and are wide (Table I and the supplement). With no second annotator there is no agreement figure.
- **Annotator and drafting bias.** The annotator built one of the compared systems (ours). Pass-1 transcripts began as SPEAK-ASR drafts. Scoring against the blind pass-2 references moved each system by about a tenth of a point, far less than SPEAK-ASR's lead. Anchoring shared by both passes can only be ruled out by an independent annotator.
- **The other own sets are tiny.** Bank is one speaker, and SVAB is synthetic speech in one voice.
- **Held-out noise is held-out files of familiar types.** No system trained on these noise files, but babble, music and noise are types the training mixed in. Robustness to unseen noise types is not tested.
- **SiWild speakers and noise level are not described.** Speakers (count, gender, age, dialect) were not annotated, and no SNR was measured for the clips. The transcription rule for English is a per-word judgment (said as English: Latin script; loanword said the Sinhala way, e.g. කාර් 'car': Sinhala script), with no list fixed in advance; the 118 Latin tokens are in `eval/results/siwild_latin_tokens.tsv`. Colloquial forms are written as spoken.
- **Video-level evidence is weak.** With seven videos (17/17/17/15/13/2/1 clips), a sign test over videos cannot go below p = 0.016; SPEAK-ASR's lead in 6 of 7 videos gives p = 0.125, and its video-level bootstrap does not survive Holm correction over all 200 comparisons (adjusted p = 0.062).
- **Code-switched clips are concentrated.** 17 of the 34 clips with English come from one career talk. Without that video, EN recall is 33% for ours and 71% for SPEAK-ASR (58 words).

## Training and comparison
- **Partial distillation from a compared system.** Stage 2 uses 3.4 h of podcast labels from SPEAK-ASR and keeps clips that stage 1 already agrees with. Part of our gain over the base model may come from SPEAK-ASR's knowledge.
- **Training variance.** Stage 2 was trained with three seeds; across them, no set's standard deviation exceeds 0.5 points. Stage 1 was trained once. Stage-2 training took 5.5 h on one RTX A4000 (the seed repeats 5.0–7.2 h). The stage-1 training log was overwritten when the run was resumed, so its training time is not reported.
- **Overlap with baselines' training data.** Several baselines do not disclose their training data, so "no known overlap" with our test sets is not proof of none. SPEAK-ASR trained on 7,473 SA-B utterances, so it is not blind on SA-B.
- **Code-switching.** Our lead on code-switched speech is mostly the spelling convention (English words written in Latin script, as in our references). With script-blind scoring, SPEAK-ASR is ahead of ours on SiWild and SVAB.
- **Not the most accurate system.** SPEAK-ASR's Whisper-medium is more accurate on SiWild. With our word model, TriLinSL is more accurate in noise and music on bank speech. Qwen3-ASR and TriLinSL are more accurate on SA-B.
- **The real-noise module only helps in heavy noise.** Alone it changes nothing measurable on SiWild or the clean sets.
- **Our CTC lead is an English-word lead.** On the 48 SiWild clips without English, janiduchamika XLS-R with our word model is level with ours (8.9 vs 9.0%, p = 0.93); our lead over the CTC models comes from the 34 clips with English (15.4 vs 31.4%). Over the whole set and script-blind, ours is 7.9 vs 8.6.
- **The stage-2 gain is not only "conversational data".** The arm without the real-noise module also adds OpenSLR-52 replay, 20,000 more updates and 3.4 h of SPEAK-ASR podcast labels, so the gain cannot be credited to conversational speech alone.
- **Word-model corpus filter.** The corpus was filtered against our own validation and development-test transcripts, not against the public test sets chosen later. Overlap with each set is in the appendix table of test sets; dropping overlapping clips changes our CER by at most 0.3 points on any set.
- **Whisper baselines ran without a word model.** Our CTC models use an n-gram word model; the Whisper fine-tunes were decoded without one.

## Speed and deployment
- **Hardware coverage.** CPU timing is on one Apple M3 laptop. GPU timing is on one RTX A4000 at batch size 1. Lambda timing is in one region (ap-south-1), at December 2026 on-demand prices.
- **Lambda thread settings matter.** Below 10 GB, Lambda shows more cores than its CPU quota. ONNX Runtime's default, one spinning thread per visible core, then runs slower and varies from run to run. The appendix reports both settings for every system and memory size. The deployment table shows each system at its own faster setting, because no single rule is fair to both: pinning halves our 4 GB RTF (0.28 to 0.16) but makes SPEAK-ASR 2.5 times slower at 10 GB (1.41 to 3.46). At 10 GB, one pinned pass in five for each of our models ran about twice as slow from its first clip to its last. Each pass runs in one Lambda environment, so this is most likely the host, but we did not prove it. Those passes stay in the means: the 24-layer 10 GB RTF is 0.084 with them and 0.068 without. Lambda timings are 3–5 passes per setting from one region (ap-south-1) over two days, so absolute costs may move by a few tens of percent; the 14–17x cost gap is far larger than that.
- **int8 CPU output depends on the runtime.** The same int8 model and audio gave different text on 5–20 clips per test set between ONNX Runtime environments, CPU types and thread counts, though each environment repeats itself exactly. SiWild CER with the word model ranged 11.4–11.7% across the Mac reruns and Lambda (Arm and x86, 2–10 GB). The paper uses the Mac rerun of 24 Dec 2026, whose environment is recorded (ONNX Runtime 1.32.0); the earlier run is kept in `eval/results/superseded/`. Differences under about 0.3 points between CPU builds should not be read as real.
- **Live use costs accuracy.** Cutting audio at pauses into segments of at most 5 s, as a live service would, raises SiWild CER from 11.4% to 12.3% with the word model, and to 14.1% at 3 s (appendix table). Streaming or overlapping segments were not tried.
- **Cold starts.** Cold starts take 9–14 s for ours and 21–78 s for SPEAK-ASR (medians). The first start after deploying a new image took up to 111 s. A near-real-time service needs warm (provisioned) instances, which add cost not included in the per-hour figures.
- **Client round trips** were measured from Germany to ap-south-1, so they include about 1.2 s of network time.

## Release
- **Licence.** The weights are for research use only (CC BY-NC), because part of the stage-2 data carries that licence.
- **Identifiability and removal.** SiWild names each source video and channel, as CC BY attribution requires, so speakers can be identified from the public videos. Consent beyond the public licence is not documented; a clip is removed on request through the GitHub repository's issue tracker.

## Added after the independent deployment review (2026-12-24)
- **Whisper baseline on Lambda ran in one build only.** SPEAK-ASR was run on Lambda as CTranslate2 int8 on Arm. Its x86 and PyTorch builds were not run there; on the M3, CTranslate2 was its slower path. The cost gap is 14–17x with each system at its faster thread setting and at least 9x at equal memory and threads; a faster Whisper build could narrow it.
- **Real time on Lambda means warm.** Cold requests are slower than real time in almost every setting; the cold-start gap between systems is mostly decoding time, not model loading.
- **Short clips only.** Lambda clips were 5–15 s, so the 20 s chunking of `transcribe.py` was not exercised there. Lambda's 6 MB request limit allows about 2 minutes of base64 WAV per request, and the 2 GB 24-layer function used all of its memory.
- **Cost per audio hour excludes** keeping instances warm and billed cold-start time.

## Added after the independent reproducibility and Sinhala-data reviews (2026-12-24)
- Two SiWild clips are sung English (`Y9wLKbgyP8A_00924`, a carol whose reference keeps SPEAK-ASR's misheard draft; `CuM9s0HUQpI_00272`, "happy birthday to you"). They were kept so that numbers stay reproducible; without them ours is 11.0% and SPEAK-ASR 8.9% CER (gap 2.2, not 2.9, points; analyze.py T12).
- SPEAK-ASR's per-clip lead is only borderline after Holm correction (adjusted p 0.030–0.082 depending on bootstrap seed).
- Transcription conventions were applied imperfectly by the single annotator: digits in 9 clips, spelling variation within videos, two loanwords respelt in English in pass 2, and pass-1 spellings that follow the SPEAK-ASR draft. The measured 0.1-point draft bias comes almost entirely from the two respellings, so wider anchoring is not ruled out.
- The script-blind CER is coarse (vowels, ර/ය and repeats dropped, also in Sinhala words) and not on the CER scale; it is a diagnostic, not a bound.
- Ethics: clips were not screened for children's voices; news clips contain allegations against named people; background music is third-party; the news transcripts are not CC BY. The legal basis for training on the 46 podcast videos (EU text-and-data-mining exception, YouTube terms) is not analysed, and their list is not published.
