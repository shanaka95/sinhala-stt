# Peer Reviewer 3: practical deployment and data ethics

Reviewer identity: a speech-product engineer who deploys ASR in call-centre and voice-app settings, with working knowledge of dataset licensing and consent for community-sourced speech.

Scope: §VI-F (Speed and deployment), Table IV, appendix Tables XI (speed), XII (Lambda) and XIII (segments), the Availability, Ethics and AI Use section, and stakeholder coverage in §I, §III and §VII Limitations. I read the whole manuscript (main.pdf with the appendix, supplement.pdf, all .tex sources, tables/numbers.tex, notes.tex). I recomputed every Lambda figure from the raw per-request log `eval/results/speed/lambda.jsonl` (10,770 rows) with my own script. I read the handlers and benchmark scripts in `deploy/lambda/` and `deploy/lambda_whisper/`, plus `eval/speed_cpu.py`, `eval/segments.py`, `eval/whisper_tokens.py` and their JSON and log outputs. I checked prices against the AWS price-list file for ap-south-1 and checked licences on the Hugging Face API, OpenSLR and GitHub. I did not read other reviewers' reports or earlier reviews.

## What I verified and found correct (strengths)

- **Every Lambda number in Table XII matches the raw log.** That covers RTF, median and p90 duration, $/audio-hour, cold-start median and maximum, CER, and the thread and spin variants. For example, for ours 24-layer at 10 GB pinned I get 405 rows, RTF 0.084, median 0.76 s, p90 1.50 s and $0.040. For SPEAK-ASR at 10 GB default I get RTF 1.410, median 14.40 s and $0.677. For ours at 2 GB default, cold starts are 13.9 s median and 111.4 s maximum. Lambda's "Billed Duration" and "Duration" agree to within 1 ms, so the table's use of Duration is fine.
- **The cost formula is right, and so are the prices.** The AWS price list for ap-south-1 (first tier) gives Arm $0.0000133334 and x86 $0.0000166667 per GB-second, as the caption says. Example: 0.084 × 10 GB × 0.0000133334 × 3600 + $0.000072 = $0.0404.
- **The cost-ratio claims check out.** "14–17×" at each system's faster setting: 0.440/0.032 = 13.8, 0.464/0.030 = 15.5, 0.677/0.040 = 16.9. "At least 9× at equal memory and threads": the minimum is 4 GB default, 0.497/0.054 = 9.2. "A ninth or less" (Discussion and Conclusion) follows.
- **The M3 CPU comparison is like-for-like on threads.** Both our ONNX Runtime runs and the PyTorch and CTranslate2 baselines use all 8 cores (`speed_cpu.py`: ONNX Runtime default; `speed_cpu_others.py`: `torch.set_num_threads(os.cpu_count())`, `cpu_threads=os.cpu_count()`). SPEAK-ASR is shown at its faster CPU build (PyTorch fp32, 0.907) rather than CTranslate2 (1.527), which is fair to the baseline.
- **The GPU SPEAK-ASR run uses the merged LoRA.** Its parameter count is 763.9M, so there is no unmerged-adapter slowdown.
- **Segment-length numbers in Table XIII match `eval/segments.log` after rounding.** The 448-token figures match `results/speed/whisper_tokens.json`: 19.3 tokens/s, 10.4 tokens per Sinhala word, 23 s.
- **Much of the measurement is done with care and reported openly.** The paper reports both thread settings, keeps the anomalous slow pass in the mean, uses its own baseline handler with the same event and reply format, and carries the CER of the texts Lambda returned as a build check. The 448-token analysis is a useful, original practical note for anyone deploying Whisper on Sinhala.
- **The ethics paragraph is more candid than most.** It names the non-commercial and unlicensed training data, the lack of creator opt-in, the missing screening for children's voices, and the allegations in the news clips, and it gives a removal route. The licence facts it does state are correct. WorldSpeech is CC BY-NC 4.0 (HF `disco-eth/WorldSpeech`). Exactly four Hub training sets carry no licence tag (SPEAK-ASR youtube, SPEAK-ASR openslr, the code-switched set, biz-brains). Bank is MIT, SVAB is CC BY 4.0, SinhalaASR-Bench is CC BY-SA 4.0, omniASR is Apache-2.0, and YODAS2 is CC BY 4.0 on the Hub.

## Findings

### MAJOR 1: The "cold start" comparison measures time to first result, not cold-start overhead, and overstates the gap
**Where:** §VI-F, last sentences ("Cold starts … take 9–14 s for ours and 21–78 s for SPEAK-ASR (medians)"); Table IV "Cold" column; Table XII "cold s".

**What is wrong:** The cold figure is the round trip of the first request, which includes recognising a 10.5 s clip. The handlers log the wait for model loading (`wait_ms`) separately. Medians from `lambda.jsonl`:

| Function | Load wait 2 / 4 / 10 GB (s) | Recognition inside the cold request (s) | Cold round trip (s) |
|---|---|---|---|
| Ours 24-layer, Arm | 9.1 / 6.5 / 6.5 | 3.6 / 3.0 / 1.1 | 13.9 / 10.3 / 8.9 |
| SPEAK-ASR, Arm | 25.6 / 12.3 / 6.3 | 49.1 / 28.3 / 13.5 | 78.2 / 41.3 / 20.6 |

At 10 GB the start-up overhead is the same for both systems (about 6.5 s). Most of the "21–78 s" is SPEAK-ASR's ordinary decoding time, which the warm-RTF columns already count. `paper/LIMITATIONS.md` says this ("the cold-start gap between systems is mostly decoding time, not model loading"), but the paper text does not.

**Why it matters:** A practitioner sizing provisioned concurrency or a warm-up strategy needs the load overhead. The current wording suggests the CTC model starts 2–6× faster, which is true only at 2–4 GB.

**Fix:** Report the load wait as "cold-start overhead" (ours 6.5–9.1 s, SPEAK-ASR 6.3–25.6 s) and keep time-to-first-result as a separate column, or say in one clause that the cold figures include recognising a 10.5 s clip.

### MAJOR 2: The Lambda cost ratio is measured against the Whisper baseline's slower build, and the text calls this "its faster thread setting" without saying so
**Where:** §VI-F ("costs 14–17 times as much"), Discussion (ii) ("a ninth or less"), Conclusion ("at a ninth or less of the Whisper baseline's cost"), Table IV.

**What is wrong:** On Lambda, SPEAK-ASR ran only as CTranslate2 int8. On the M3, which is also Arm, that build is 1.68× slower than its PyTorch fp32 build (Table XI: 1.527 vs. 0.907) and 1.2 points less accurate (CER 9.9 vs. 8.7). For our model, the paper tuned four variants per memory size (default or pinned threads, each with and without spin-waiting) and picked the best. SPEAK-ASR got two. If the M3 ratio carried over to Graviton, the gap at 4–10 GB would be about 8–10× rather than 14–17×. This is an estimate, not a measurement. PyTorch fp32 Whisper-medium needs about 3 GB, so it could run at 4 and 10 GB. The handler also raises `max_length` to 896 and re-decodes on a runaway output, so SPEAK-ASR's latency includes repetition loops that a production service would cap by audio length. I did not count how often this happened.

**Why it matters:** "A ninth or less" is a headline claim in the Conclusion. As written, it holds for one build of the baseline, and the paper's own M3 data shows that build to be the slower one.

**Fix:** Either run SPEAK-ASR's PyTorch fp32 (or ONNX) build on Lambda at 4 and 10 GB, or qualify the Discussion and Conclusion: "against its CTranslate2 int8 build, which was its slower CPU build on the M3; a faster build could narrow the gap". The body sentence "its other builds were not run on Lambda" is there, but the Conclusion drops the qualification.

### MAJOR 3: Per-audio-hour cost leaves out what a low-volume live service actually pays
**Where:** §VI-F ("so a near-real-time service needs warm instances"); Table IV; Conclusion ("on warm AWS Lambda instances").

**What is wrong:** The $/audio-hour figure assumes the function is always busy and warm. The paper says warm instances are needed but does not say the cost of keeping them warm is excluded (LIMITATIONS.md does). The ap-south-1 price list gives provisioned concurrency on Arm at $0.0000035988 per GB-second. Keeping one 4 GB instance warm therefore costs about $0.052 per wall-clock hour, and one 10 GB instance about $0.130 per hour. Both exceed the $0.030–0.040 per audio hour quoted. For a call-centre or voice app at modest load, keeping instances warm, not transcription, dominates the bill. The 20-request burst (all cold, 11.7 s median) shows that scale-out under load also hits cold starts.

**Fix:** Add one sentence to §VI-F, for example: "Per-hour costs exclude provisioned concurrency (about $0.05 per hour for one warm 4 GB Arm instance in ap-south-1) and billed cold-start time; at low load these dominate." Move the burst result into the body.

### MAJOR 4: The licence explanation leaves out the largest training source and its ShareAlike term
**Where:** Availability ("The weights are for research use only, because WorldSpeech is CC BY-NC 4.0, four Hub training sets carry no licence tag, and the podcast clips …"); §VII Limitations ("because part of stage 2 is CC BY-NC").

**What is wrong:** OpenSLR-52 is "Attribution-ShareAlike 4.0 International" (openslr.org/52; the SinhalaASR-Bench card also says CC BY-SA 4.0). It supplies 176.9 h of stage 1 and 80 h of stage 2, the bulk of training. Its untagged Hub mirror (SPEAK-ASR/openslr-sinhala-asr) does not remove the upstream terms. The word model also draws on Wikipedia (CC BY-SA 4.0), and FineWeb-2 is ODC-By. If trained weights or the shipped `lm.bin` count as adaptations, which is legally unsettled, ShareAlike and NonCommercial cannot both be met. The weights are tagged CC BY-NC 4.0 on the Hub (`shanaka95/sinhala-stt`), while the local repo README says "license: other / mixed-research-only". The two disagree.

**Why it matters:** Downstream users decide what they may do based on this paragraph. Naming only the NC source suggests the weights become freely usable once WorldSpeech is removed, which may not be so.

**Fix:** Name OpenSLR-52 (CC BY-SA 4.0) and Wikipedia (CC BY-SA) in the licence sentence. Add: "whether trained weights are adaptations under ShareAlike is unsettled; we release them for research only and make no licence-compatibility claim." Make the Hub tag and the repo README agree.

### MAJOR 5: Cheap ethics safeguards were not done, and the legal basis for using identifiable voices is not stated
**Where:** Availability section ("We did not screen clips for children's voices; the news clips report allegations against named people"; podcast clips "without their creators' opt-in").

**What is wrong:**
- **Children's voices.** SiWild is 14.2 minutes long, so screening it for children's voices is a quarter-hour of listening. The set includes a party vlog with a sung "happy birthday to you" (CuM9s0HUQpI_00272) and family travel vlogs. Disclosure is not a substitute for doing a check this cheap.
- **Allegations.** The released `siwild.jsonl` contains full verbatim transcripts of 17 news clips that "report allegations against named people" (the dataset card adds ethnic and religious conflict). These people did not choose to be in a benchmark. Republishing unproven allegations against named individuals in a dataset is a privacy and defamation exposure, separate from copyright.
- **Data-protection basis.** The author is in Germany. Recordings of identifiable people are personal data under the GDPR, and the release names channels so speakers can be identified. The paper gives no legal basis, for example the scientific-research provisions with safeguards.
- **Podcast training.** For the 46 standard-licence podcast videos, neither the paper nor LIMITATIONS.md analyses the EU text-and-data-mining exception (which honours machine-readable opt-outs) or YouTube's terms on downloading. The video list is not published, so creators cannot find out whether they are included.
- **Creator vs. speaker.** CC BY is a copyright licence from the uploader. It does not cover the rights of other people audible in a clip, such as passers-by in a city walk or party guests. The removal route covers SiWild clips but nothing for the training data: a podcast creator who objects has no route.

**Why it matters:** These are the questions an ethics chair or a data-protection officer at a company adopting the benchmark will ask first. Each has a cheap fix.

**Fix:**
1. Listen to the 82 clips for children's voices and state the result.
2. For the news clips, either redact personal names in the released transcripts, release those 17 transcripts on request only, or drop the programme and report SiWild-65 alongside SiWild-82.
3. Add one sentence on the GDPR basis and one on the TDM/opt-out position for the podcast videos.
4. Publish the 46 video IDs, or offer a lookup, with a removal and retraining commitment, for example to exclude them from the next release.

### MINOR 6: The 448-token note understates the risk and leaves out the implication for SiWild
**Where:** §VI-F, last sentence.

**What is wrong:** The 23 s figure uses the average rate (19.3 tokens/s). The densest SiWild clip needs 376 tokens and is at most 15.4 s long, so dense speech reaches about 24 tokens/s and the limit at about 18 s or less. That limit also includes 3–4 special prompt tokens, and up to 224 more when `condition_on_previous_text` is on, which is the long-form default. Whisper's standard 30 s windows will therefore truncate Sinhala output. SiWild clips (at most 15.4 s) never reach this regime, so SPEAK-ASR's SiWild accuracy is measured where its main deployment weakness cannot appear. The paper's own handler had to raise CTranslate2's limit to avoid cuts at 224 tokens.

**Fix:** One clause: "dense speech reaches it in about 18 s, and prompt conditioning shortens it further; Whisper deployments for Sinhala need windows of about 15 s, which SiWild's clips do not exceed."

### MINOR 7: The segment-length study does not test what a live service needs
**Where:** Table XIII; §VI-F ("for live use").

**What is wrong:**
- **No long audio.** All clips are at most 15.4 s, so L = 20 (the shipped setting) means no segmentation, and L = 8 cuts only a few clips. The study never tests long recordings such as a 10-minute call.
- **Our model only.** It is run for our model alone. Whether Whisper or the other CTC baselines degrade more at 5 s, which is what a practitioner choosing a live system needs, is not shown.
- **No latency figure.** No end-to-end live latency is given: up to L seconds of buffering, plus recognition, plus network (about 1 s from Germany).
- **No telephone test.** The Introduction cites "calls", and stage 2 adds 8 kHz μ-law augmentation, but no test set is real narrow-band telephony.

**Fix:**
- Run the same segmentation for SPEAK-ASR and janiduchamika with the word model.
- Report one long-form result (for example the Omni clips longer than 28 s, or concatenated SiWild per video).
- State the latency budget for L = 5 (about 5 s + 0.3 s + network).
- Add "no telephone-channel test data" to Limitations, or drop "calls" from the motivation.

### MINOR 8: The 2 GB configuration ran at its memory ceiling
**Where:** Table IV and Table XII, 2 GB rows.

**What is wrong:** In the raw log, our 24-layer function at 2 GB reports a maximum memory use of 2,031–2,048 MB (2,048 MB with pinned threads), and SPEAK-ASR reaches 2,036 MB. The cheapest configuration in Table IV therefore has no headroom. Longer audio, the 20 s chunking path or a larger beam could cause out-of-memory failures. LIMITATIONS.md notes this; the paper does not.

**Fix:** Add "max memory used" to Table XII, and recommend 3–4 GB as the smallest safe setting.

### MINOR 9: Table IV rows mix configurations, and the headline 10 GB figure rests on a noisy setting
**Where:** Table IV; §VI-F ("returns a typical clip in 0.8 s").

**What is wrong:**
- **Mixed configurations.** In the 2 GB and 10 GB rows for our model, RTF and cost come from pinned threads while "Cold" (13.9 s, 8.9 s) comes from the default-thread setting. Pinned cold starts are 11.4 s (2 GB) and 8.4 s (10 GB) for comparable requests.
- **Noisy setting.** The headline 10 GB figure uses the pinned run (RTF 0.084 ± 0.035, one pass in five twice as slow) rather than the default (0.103 ± 0.005). Picking the faster of two noisy settings after the fact favours our model slightly.

**Fix:** Say in the caption that the cold figures are from the default setting. Either report the default 10 GB figure in the text, since it is more stable, or give both.

### MINOR 10: On the M3, the int8 build is slower than fp32, and slower than a same-size baseline
**Where:** §V ("An int8 ONNX build runs on CPU"); Table XI.

**What is wrong:** Our 24-layer model runs at RTF 0.062 in int8 ONNX greedy but 0.048 in PyTorch fp32. janiduchamika XLS-R, a model of about the same size, runs at 0.048 in int8 ONNX. So the int8 build buys size and memory (341 MB), not speed, on this CPU. Something in the `transcribe.py` path appears to add about 30% over a plain ONNX run.

**Fix:** State why int8 was chosen (size and memory on Lambda). Check whether the extra time comes from pre-processing or chunking.

### MINOR 11: Licence wording for SiWild itself
**Where:** §III, paragraph "Statistics and licence" (it contains no licence statement); Availability.

**What is wrong:**
- The heading promises a licence, but the paragraph states none.
- YouTube's CC option is CC BY 3.0 (per Wikimedia Commons; YouTube's help page names no version), while the transcripts are CC BY 4.0.
- The Hub repository tag is a single `cc-by-4.0`, although the news transcripts are "research evaluation only" and some background music is third-party.
- The rebuild instruction "download video 7-W6OEWwie0" sends users into YouTube's download terms.
- The news video was uploaded on 21 December 2026. If it is taken down, 21% of the test set cannot be rebuilt.

**Fix:**
- State "audio CC BY 3.0 as marked on YouTube; transcripts CC BY 4.0 except the 17 news transcripts" in §III.
- Set the Hub tag to `other` with this split.
- Report a SiWild-65 (CC BY only) score alongside the full score, so the result survives the video's removal.

### MINOR 12: One compared baseline is no longer publicly reachable
**Where:** §V Systems, ref. hf_trilin.

**What is wrong:** On 25 Dec 2026, `huggingface.co/TriLinSL/w2v-bert-2.0-sinhala-30h` and its API return HTTP 401, while the organisation's other models are listed. The repository may have been made private or removed. This may be temporary, and I could not verify the cause.

**Fix:** Recheck before submission. If it is still gone, note "accessed Dec. 2026, no longer public" and keep its per-clip outputs in the release so the comparison stays auditable.

## Stakeholder scope (focus item 4)

**What I checked:** who the paper says benefits, who bears the cost, and who the test set may leave out, using §I, §III, Table XV, `release/siwild/siwild.jsonl` and the Limitations section.

**Who benefits.** The paper implicitly serves Sinhala ASR researchers and developers, and through them Sinhala speakers who use voice apps (§I mentions "vlogs, calls and meetings"). Its claims are scoped carefully as benchmark and research claims. That is appropriate, given the research-only weights.

**Who bears the cost.**
- The creators of the six CC BY channels, whose names are published as attribution requires.
- People audible in those videos who are not the uploader.
- The 46 standard-licence podcast creators, whose speech trained the model without opt-in and who cannot find out they are included.
- The named subjects of the news allegations.

The paper names each group, which is good, but the remedies are uneven (MAJOR 5). I found no evidence of actual harm and do not assume any.

**Who may not be represented.**
- **Few independent sources.** Five videos supply 79 of the 82 clips; the city walk gives 2 and the party vlog 1.
- **Code-switching dominated by one source.** 17 of the 34 code-switched clips come from one career talk. Code-switching results therefore largely reflect one speaker's style, which §III states.
- **Diaspora speakers.** At least one source is outside Sri Lanka: the city-walk reference reads "පැරිස් වල" (in Paris). The career talk may also be by a diaspora speaker; I did not verify this.
- **Unknown speaker mix.** Speakers were not annotated, so gender, age and regional dialect cannot be checked.
- **Missing genres and groups.** Genres are vlogs, talks and one TV news programme. There is no telephony, no elderly or rural speech that could be identified, no speech from Tamil-L1 speakers of Sinhala, and no speech over music, which was 46 of the 48 rejections and is common in real vlogs.
- **Spelling convention.** The convention (English words in Latin script) scores users who write loanwords in Sinhala script as wrong; §VI-E says this.

**Suggested addition to §VII.** One sentence: "SiWild's speakers are mostly adult presenters and vloggers, some outside Sri Lanka; telephone, rural, elderly and Tamil-L1 Sinhala speech, and speech over music, are not represented."

## Items I could not verify
- Whether the SiWild clips contain children's voices (I did not listen to audio).
- Whether OpenSLR-52's ShareAlike term binds trained weights (legal question; I flag it only as uncertain).
- How SPEAK-ASR PyTorch would perform on Graviton (the 8–10× figure is an extrapolation from the M3, not a measurement).
- How often SPEAK-ASR hit the runaway-decode fallback on Lambda.
- The licence of the commercial TTS voice used for SVAB.
- Why the TriLinSL repository returns 401.

## Recommendation: Major revision

All the deployment numbers I checked against the raw logs are correct. The required changes are wording, one short listening check, and optionally one extra Lambda run. No core claim falls, but the cold-start framing, the Lambda cost claim in the Conclusion, the licence explanation and the ethics safeguards should be fixed before submission.

**3-line summary:**
1. Every Lambda, CPU, GPU, segment and token number matches the raw logs and AWS ap-south-1 prices; the measurement work is careful and openly reported.
2. The cold-start gap is mostly decoding time (load overhead is equal at 10 GB). The "ninth of the cost" claim is against the Whisper baseline's slower build, and warm-instance cost is excluded.
3. The licence note leaves out OpenSLR-52's CC BY-SA. Children's-voice screening is cheap but not done. Named allegations ship in transcripts, and there is no GDPR or TDM basis and no removal route for podcast training data.
