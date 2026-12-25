# Editorial decision — STT paper, publish-readiness review (25 Dec 2026)

**Decision: Major revision, fixable by re-analysis of released outputs and rewording; no new experiments required for submission.** All five seats recommended Major revision.

Provenance: five seats (Journal-Fit, Methodology, Domain, Practice/Ethics, Devil's Advocate), each a fresh Claude Opus 5.5 context with no access to the others' reports; same model family, so errors may be correlated. Cards approved by the author before dispatch. The formal ARS sprint contract (paper-blind phase, checker scripts, author letter) was not run; this decision is written by the dispatching session from the five reports only.

## Devil's Advocate CRITICAL — adjudicated
**DA-1: the lead over the other CTC models vanishes when spelling is not scored.** *Partly validated.* I recomputed from the per-clip outputs (eval/analyze.py, new keys `enssplit.skel*`):
- All 82 clips, script-blind: ours 7.9 vs janiduchamika+WM 8.6, difference −0.7 [−2.1, +0.8], p = 0.35 (DA correct).
- The 34 clips with English, script-blind: ours 9.6 vs janiduchamika+WM 13.4, −3.8 [−5.8, −1.9]; survives Holm (adjusted p = 0.002) (Domain F1 correct).
- On clips without English, janiduchamika+WM is level or better under both metrics.
So "beats every CTC model" holds only under the paper's spelling convention; about three quarters of the 16-point English-clip lead is spelling, and a ~4-point lead remains after script is removed. Against SPEAK-ASR there is no English-clip difference in either metric. Required: rewrite the abstract, §VI-A, §VI-E, §VII and §VIII with these numbers; the convention is a declared choice. Not a blocker once reworded.

## Consensus items (≥2 seats)
1. Overclaims in title/abstract/bullets: "Verified", "Code-Switched" (34 of 82 clips), "compact", "each choice tested", "bias measured", "halves" without the greedy figure, "lowest error in heavy babble" (only 0 dB holds). [EIC, DA, Methodology, Domain]
2. Code-switching conclusion must follow the EN/no-EN script-blind split; skeleton metric is coarse and not on the CER scale; drop the "40% to 10%" cross-scale sentence. [DA, Domain, EIC]
3. Video-level bootstrap with 7 videos is anti-conservative → exact sign-flip test; no video-level comparison is significant (smallest possible p 0.016). [Methodology, DA]
4. Holm family was post hoc (200 comparisons) and the SPEAK-ASR adjusted p was a lucky seed → pre-specified primary family of 15 claim-bearing comparisons, 200,000 resamples. Result: SPEAK-ASR's per-clip lead is significant (adj. 0.010); janiduchamika's bank lead is not (adj. 0.061). [Methodology]
5. Pass-2 "drafting bias" wording: it measures pass-2 revisions, two of which break the stated loanword rule. Sensitivity with the Sinhala spellings restored: SPEAK-ASR − ours −3.0 (was −2.9). Reword; the references are not re-edited (author's Round-19 decision: keep published numbers reproducible). [Methodology, Domain, DA]
6. Contamination marks: add a mark for in-domain train-split use (ours on CS, Omni, SA-B; omniASR on Omni); TriLinSL and Qwen3 undisclosed on SA-B; "generalisation" → "new speakers and sentences within OpenSLR-52". [Methodology, DA]
7. Noise curve: held-out files from the same corpus and generator as training; TriLinSL+WM is best in 10 of 12 bank conditions; the module has no effect on SiWild. [DA, Methodology]
8. Deployment: cold-start figures include recognising a clip (load overhead ≈ 6.5 s for both at 10 GB); cost ratio is against SPEAK-ASR's slower CTranslate2 build; provisioned-concurrency cost excluded; speed is a CTC property (janiduchamika as fast). [Perspective, DA]
9. Licence: name OpenSLR-52 (CC BY-SA 4.0) and Wikipedia; ShareAlike/NC compatibility unsettled. [Perspective]
10. SCSE copy (`\appendixfalse`) has 9 "??" references; double-blind leaks. [EIC, Methodology note]

## Single-seat items accepted
Keywords 5 (EIC M4); findings stated in §I and a shorter conclusion (EIC M6); bibliography years/published versions/casing (Domain F5); related work additions Emond 2018, PIER 2025, Manamperi 2018 (Domain F6); Whisper decoding settings and shared word-model weights fair (Domain F7); 12-layer cost mostly the missing stage 2 (Domain F9); ablation labels describe a path, not a factorial (Methodology M6); two baselines no longer public (Domain F4, Perspective 12); representation sentence in Limitations (Perspective); int8 "within 0.3" is the largest observed difference (Methodology M8).

## Not done (needs new work or the author's decision)
- Second, draft-free transcription; re-judging rejections blind. (Methodology M3, DA-5)
- Listening to the 82 clips for children's voices; redacting names in the 17 news transcripts or releasing them on request; publishing the 46 podcast video IDs; GDPR/TDM statement beyond "not analysed". (Perspective 5, DA-11) — author decisions.
- Running SPEAK-ASR's PyTorch build on Lambda; an unseen noise type; Qwen3 under noise; an output-layer ablation; a vocabulary-masked base model; a same-data retrained baseline. (Perspective 2, DA-4/7/8, Domain F7)
- Double-blind copy and preprint timing (EIC C2, M5): author has not authorised the blind copy.

## Rejected or not adopted
- DA-9 "the cost argument does not matter because weights are NC": partly adopted (state the licence next to the cost claim); the measurement itself stands.
- EIC M1 moving the test-set table into the 6 pages: adopted only if space allows; the SCSE copy points to the supplement instead.
