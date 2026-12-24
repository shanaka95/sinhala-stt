contract_role: da

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: block
trigger: "At least one core claim is not carried by the evidence presented for it"
block_class: repairable

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

criteria_binding_unavailable

Calibration status: NOT_CALIBRATED (seat report; the panel topology is not known at seat time).

**What the paper does well.** It is unusually candid. It concedes that a larger Whisper fine-tune beats its model on its own flagship test set, flags baselines that trained on the public test splits, reports a null result for its own noise module on SiWild, and concludes that its code-switching lead on SVAB is mostly a spelling convention. Per-clip outputs are released, so every claim below could be checked against the released evidence, and I checked several of them myself.

**Strongest counter-argument.** On real noisy Sinhala speech, the recogniser has no measured acoustic advantage over an older XLS-R model. I recomputed SiWild CER from the released per-clip outputs, using the paper's own normaliser and bootstrap code (eval/norm.py, eval/analyze.py), on the 48 of 82 clips whose reference has no English word. On those clips, ours with the word model scores 9.0% and janiduchamika XLS-R with the same word model scores 8.9%. The difference is +0.1 points (95% clip bootstrap CI [-1.5, +1.7], p = 0.93; video-level CI [-0.7, +1.7]). On the 34 clips with English words, the scores are 15.4% and 31.4%. So the whole 6.8-point SiWild lead that supports "the most accurate CTC or sub-500M model" comes from the clips where the references write English in Latin script, as our model does and the CTC baselines never do (EN recall 0). The paper itself reasons that a lead caused by this convention is "not better hearing", and applies that reasoning to SVAB, but not to SiWild. The other pillars of the recogniser contribution are weaker than presented:
- The noise module changes nothing on SiWild (+0.3, p = 0.41).
- The babble advantage was measured on noise from the training corpus and recipe, against only three of the eleven public systems.
- The stage-2 gain is not isolated to conversational data; extra training is an equally good explanation.
- The "halving" against the base model falls to a 32% cut (15.3% to 10.4% greedy) on the Sinhala-only clips.

What survives intact is the test set and the contamination-aware comparison, plus a fast int8 CTC build whose Sinhala accuracy matches existing CTC models and whose advantage is writing English in Latin script. That is still a useful paper, but it is not the paper the abstract describes.

**Ignored alternative explanations and paths.**
1. Spelling convention instead of acoustic accuracy, for the SiWild CTC ranking (see C1). This is simpler, and it fits the Sinhala-only versus code-switched split exactly.
2. More training instead of conversational data, for the stage-2 gain. Stage 2 runs 20,000 updates of 180 s against at most 5,000 updates of 90 s in stage 1, re-exposes 80 h of OpenSLR-52, and gains just as much on read bank speech (-2.8) as on SiWild (-3.2). No arm keeps the stage-2 schedule and drops the conversational sources.
3. In-distribution augmentation instead of general robustness, for the 0 dB babble result. Only our model trained on MUSAN babble built by the same 3-6-speaker recipe used at test time.
4. An alternative path: a Latin transliteration pass over the English spans of an existing CTC baseline's output, with the shared word model. Given the Sinhala-only parity, this could plausibly close most of the SiWild gap at no training cost. The paper does not try it.

**Missing stakeholder perspectives.**
- Independent native-speaker annotators. Every SiWild reference comes from the author, who built one of the compared systems.
- Users who write English loanwords in Sinhala script. The scoring convention penalises their preferred output (see M6).
- Speaker groups that SiWild's seven videos, five of them effective, cannot represent: regional dialects, older speakers, telephone audio.

**Minor issues.** These are not entered in the band tables.
- The p-value threshold is misstated. The text says the comparisons behind the abstract have p < 0.001 and survive Bonferroni for about 60 comparisons. But 0.05/60 is about 0.00083, and the released summary.json gives p = 0.001 (clip level) and 0.0014 (video level) for the SPEAK-ASR comparison, and 0.0012 (video level) for the stage-2 gain. Anchor: text: §V "Bonferroni correction for our roughly 60 comparisons". Confidence 5, from recomputing the released values.
- The "sub-500M" class looks drawn after the fact. It is a cut-off that excludes exactly the two systems that beat or match ours (764M and 782M), and its only members are three Whisper-small models, the base model and janiduchamika. The paper never justifies 500M as a deployment criterion; speed and cost, which it does measure, would be the honest criterion. Anchor: text: Abstract "the most accurate CTC or sub-500M model". Confidence 4.
- "Each design choice" was not tested. The Sinhala-plus-Latin output layer, the LibriSpeech dev-set inclusion and the forced-alignment cutting have no ablation row. Anchor: text: §I "choice tested by paired bootstrap". Confidence 4.
- The training lists checked for SiWild contamination are not named in the manuscript, although the selection criterion (CC BY YouTube) matches how CC-licensed YouTube corpora are built. The released project notes say YODAS2, the SPEAK-ASR corpus, the 46 podcast videos and WorldSpeech were checked; the paper should say so. Anchor: text: §III "No video appears in any training". Confidence 3.

**Observations (not defects).** The released per-clip outputs make the Sinhala-only re-analysis behind C1 a cheap revision. Reporting CER on clips with and without English, next to the script-blind CER, would let readers separate hearing from spelling on every set. The SVAB concession sets the right precedent; it only needs to be applied to SiWild as well.

#### CRITICAL
| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| C1 | Logic chain / internal consistency (D3) | The headline recogniser claim that ours is the most accurate CTC or sub-500M model on real noisy speech is explained by the English-script convention, which the paper elsewhere calls not better hearing. Recomputed from the released per-clip outputs with the paper's normaliser: on the 48 SiWild clips with no English words, ours+WM 9.0% vs janiduchamika XLS-R+WM 8.9% (diff +0.1, 95% CI [-1.5, +1.7], p = 0.93; video CI [-0.7, +1.7]). On the 34 English-containing clips: 15.4% vs 31.4%. The paper applies the spelling-convention inference to SVAB only. Repairable by rescoping the abstract, Discussion (ii) and Conclusion, and reporting Sinhala-only CER; uncorrected, the claim does not follow from the evidence. | text: §VII "accurate CTC or sub-500M recogniser on real noisy speech" | 4 (recomputed from released outputs with the authors' scoring code) | not norm-based | not norm-based |

#### MAJOR
| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| M1 | Overgeneralization (D3) | Three problems with the noise-robustness claim. (a) The best-other-system comparison covers only three public systems: results_curve.json and results_lm_curve.json hold SPEAK-ASR, janiduchamika and TriLinSL only. Qwen3-ASR (level with ours on clean SVAB, p = 0.108), omniASR-CTC-1B, omniASR-LLM-300M, kasunw and the three Whisper-small models were never mixed with noise, so the claim that ours leads on SVAB in every condition is untested against its main SVAB rival. (b) Only our model trained on the same MUSAN noise types and babble recipe. (c) The lead holds only at 0 dB (and narrowly at 5 dB); at 20 and 10 dB babble TriLinSL+WM is better (4.2 vs 4.9; 6.7 vs 7.1). | text: Abstract "Under held-out 0 dB babble its error is 32.1%" … "against 38.0% for the best other system" | 5 (checked released curve files) | not norm-based | not norm-based |
| M2 | Logic chain / alternative explanation (D3) | The ablation does not isolate conversational data. The stage-2-data-only arm changes several things at once: the conversational sources, re-exposure to 80 h of OpenSLR-52, roughly 8 times more training audio (20,000 x 180 s vs at most 5,000 x 90 s), and 3.4 h of labels distilled from SPEAK-ASR, which also drafted the SiWild references. The same-size gains on read bank speech (-2.8) and synthetic SVAB (-2.8) fit more training better than conversational data. | text: Abstract "gain on SiWild comes from its conversational data" | 4 | not norm-based | not norm-based |
| M3 | Unsupported premise: reference validity (D3) | The drafting-bias analysis cannot detect the bias it claims to bound. Both references come from the same annotator, and pass 2 changed 6 of 82 transcripts (0.2% of letters), so the two references are nearly identical by construction and a gap of about 0.1 points is guaranteed whatever the anchoring. The annotator built a compared system and saw its unnamed hypothesis in pass 2, and our model is partly distilled from the drafting system, so shared anchoring could favour SPEAK-ASR and ours over the CTC baselines. "Verified" (title) and "bias ... measured" (Section I) overstate what one self-checking annotator establishes. | text: §VI-F "The detectable drafting bias is thus about a tenth" | 4 | not norm-based | not norm-based |
| M4 | Overgeneralization of a headline number (D3) | Much of "halves" is the convention change, not hearing. The base model writes English in Sinhala or other letters (EN recall 4%). On the 48 SiWild clips without English, fine-tuning cuts greedy CER from 15.3% to 10.4% (-4.9, p = 0.0001), a 32% reduction, and script-blind CER goes from 11.7 to 7.9. The gain is real and significant, but the abstract and conclusion's halving depends on the scoring convention. | text: Abstract "halves the base model" | 4 (recomputed) | not norm-based | not norm-based |
| M5 | Unsupported premise: test-set character (D3) | "Noisy" is asserted, never measured. Clips were selected as speech-dominant (60% of frames 10 dB above the quiet level), 46 of the 48 rejected candidates were removed for music, no SNR or noise-level distribution is reported, and the noise module has no effect on SiWild. A rival reading, that SiWild mainly tests conversational domain shift at moderate SNR, is not ruled out. That weakens both the title and the inference that SiWild is the test with unseen acoustics. | absence: §III and Tables XIII-XIV — expected an estimated SNR or noise-level distribution for the 82 kept SiWild clips; checked §III, §VI-C, Tables XIII and XIV, supplement Tables I-XIV, LIMITATIONS.md | 3 | not norm-based | not norm-based |
| M6 | Unsupported premise about who benefits (D3) | The value of the code-switching lead, and per C1 of the SiWild CTC lead, rests on the claim that Latin-script English is what users type and need. No user study, corpus count or citation supports it, and users who write loanwords in Sinhala script are scored as wrong. | text: §VI-E "since Latin-script English is what users type and what search" | 3 | not norm-based | not norm-based |
