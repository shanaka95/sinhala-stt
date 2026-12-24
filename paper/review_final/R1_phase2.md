contract_role: methodology
## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "Uncertainty, multiple-comparison or contamination procedures are present and broadly appropriate but under-specified"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "Claims are directionally supported but worded more strongly than the evidence"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

criteria_binding_unavailable

### Reviewer Information

Reviewer role: Peer Reviewer 1 (Methodology). Identity: ASR evaluation methodologist with a statistics background (paired and cluster bootstrap for speech recognition, benchmark contamination audits, annotation-bias measurement in small test sets). Review focus: whether the uncertainty estimates, multiple-comparison statement, annotation-bias test, contamination controls, count consistency and ablation design can carry the headline claims at the stated confidence. No Target Criteria Brief was supplied, so I make no venue-alignment claim.

### Recommendation

Recommendation signal from this seat: Major Revision. Confidence score: 4 (core expertise in ASR evaluation statistics; I re-derived several numbers from the released per-clip outputs and summary files, but did not rerun any model).

### Summary Assessment

The paper releases SiWild (82 verified clips of noisy, partly code-switched Sinhala from seven YouTube videos), compares 11 public recognisers and a fine-tuned 316M CTC model on eight test sets with per-system training overlap stated, and reports ablations, a held-out noise curve, an annotation-bias check and deployment timings. For a short resource-plus-system paper, the evaluation is unusually careful. Training overlap is disclosed per system and set. Clip-level and video-level paired bootstraps are both run. Stage 2 is repeated with three seeds. Every table is generated from released per-clip outputs, and I could reproduce the key numbers from summary.json. The main weaknesses are inferential, not fatal. The single sentence that guarantees significance for the abstract's claims is contradicted by the released p-values. The video-level bootstrap rests on seven clusters, two of them with one or two clips. The stage-2 ablation is a two-step decomposition that does not isolate "conversational data" from the other changes in stage 2, including labels distilled from the strongest baseline. The word-model contamination filter as described in §IV is contradicted by the paper's own overlap table. None of these overturns the main result: the fine-tuned model is far better than its base, and it is the best CTC or sub-500M system on SiWild. Several claims, however, need re-analysis or narrower wording, hence Major Revision.

### S1: Per-system, per-set contamination disclosure
Table XIII and the daggers in Table I state, for every public split, which systems trained on its speakers, sentences or source videos, and the SA-B clean subset removes word-model overlap. Low-resource ASR comparisons rarely give this, and it lets readers discount SA-B and YouTube scores correctly (e.g., heymeowcat scores 3.6% on SA-B but 34.1% on SiWild).
**Evidence Anchor**: `table: Table XIII — "Overlap with training data" column for all seven sets`

### S2: Cluster-aware uncertainty on the headline set
The authors recognise that clips from one video are not independent and add a video-level bootstrap, a per-video table (Table XIV) and a leave-one-video-out check for the SPEAK-ASR comparison (released summary.json `lovo`: SPEAK-ASR leads by 2.3–3.5 points whichever video is dropped).
**Evidence Anchor**: `text: §V Metrics "for SiWild we also resample whole videos"`

### S3: A real, partly informative annotation-bias test
Pass-1 references were drafted only from SPEAK-ASR, before the annotator saw the author's own system. Scoring both systems against pass-1 and pass-2 references (SPEAK-ASR 8.7 vs 8.8; ours 11.7 vs 11.7) therefore tests directly whether pass 2's display of the author's hypothesis helped the author's system. The paper also states what the test cannot rule out.
**Evidence Anchor**: `text: §VI-F "anchoring shared by both passes needs a second annotator to rule out"`

### S4: Script-generated tables with released claim validation
All appendix tables come from eval/analyze.py and eval/make_tables.py. The released validation.json records checks V1–V7 against the paper's numbers; the only failure is a 0.001 $/h rounding difference in one x86 Lambda row, a value not used in the paper's claims. Repeated GPU runs gave identical output on 82/82 clips.
**Evidence Anchor**: `text: Appendix A "nothing is typed by hand"`

### S5: The paper corrects its own code-switching claim
The script-blind CER removes the advantage the Latin-script reference convention gives the authors' model. The paper then concedes that SPEAK-ASR is ahead on SiWild and SVAB under that metric. This is the right control, and it is reported against the authors' interest.
**Evidence Anchor**: `text: §VI-E "Our code-switching lead is therefore mostly the spelling convention, not better hearing"`

### S6: Seed variance reported for the final stage
Stage 2 is repeated with three seeds; the largest s.d. is 0.5 points (SiWild with word model 11.6 ± 0.1), which bounds training noise for the stage-2 comparisons.
**Evidence Anchor**: `table: Table VI — "Stage 2 repeated with three seeds" rows`

### W1: The blanket significance and Bonferroni statement is contradicted by the released p-values
**Problem**: §V says every bootstrap comparison behind the abstract's claims has p < 0.001 and survives Bonferroni for "roughly 60" comparisons. Bonferroni at α = 0.05 over 60 tests needs p < 0.05/60 ≈ 0.00083, so p < 0.001 is not enough to establish it. The released results/summary.json also shows that the abstract's SPEAK-ASR claim ("is better (8.8%)") has clip-level p = 0.0010 and video-level p = 0.0014. The stage-2 effect behind the abstract's "final stage's gain on SiWild" has video-level p = 0.0012. None of these is below 0.001, let alone below 0.00083. Two further abstract claims have no bootstrap test at all: the 0 dB babble comparison (noise-curve results are draw means; see W5), and "without measurable loss" in int8, which rests on non-significance. The comparison family ("roughly 60") is never listed, and p is floored at 1/10,000 by the code (`max(p, 1/n)`).
**Evidence Anchor**: `text: §V Metrics "which survives a Bonferroni correction for our roughly 60 comparisons"`
**Why it matters**: This sentence is the paper's only multiplicity guarantee for its headline claims. It is false for at least one abstract claim at both resampling levels, and it cannot apply to two others.
**Suggestion**: List the comparison family explicitly (a supplement table: comparison, set, level, Δ, CI, p). Report exact bootstrap p-values with their floor. Apply Holm or Bonferroni to that list and state which abstract claims survive at which level. Phrase the int8 claim as an equivalence statement with a margin (see W6).
**Severity**: Major
**Confidence**: 5 — core expertise: multiple-comparison control; values read directly from the released summary.json

### W2: Video-level intervals rest on seven unequal clusters
**Problem**: The video bootstrap resamples 7 videos. Two of them contribute 2 and 1 clips (0.4 and 0.1 minutes), and in those two videos per-video CERs swing from 0% to 119%. Percentile cluster bootstraps with this few clusters are known to be too narrow (anti-conservative). An exact sign-flip or permutation test over 7 videos cannot give a two-sided p below 2/128 ≈ 0.016, yet video-level p-values of 0.0006–0.0014 are reported. Table XIV shows what the per-video data support. SPEAK-ASR beats ours in 6 of 7 videos (sign test, two-sided p ≈ 0.125). Ours with the word model beats the base model in 6 of 7 videos (p ≈ 0.125), and in all 5 videos with 13 or more clips (p ≈ 0.06).
**Evidence Anchor**: `dataset: SiWild — 82 clips from 7 videos with Kept counts 17/17/17/15/13/2/1 (Table XIV)`
**Why it matters**: The paper presents the video-level CIs as the conservative confirmation of the headline SiWild claims (fine-tuning gain, SPEAK-ASR's lead, stage-2 gain). With 7 clusters these intervals and p-values overstate the precision. The directions are consistent, but the confidence is weaker than reported.
**Suggestion**: Add a few-cluster method that suits 7 units: an exact sign-flip or permutation test over videos, a wild cluster bootstrap, or a mixed-effects model with a video random effect. Report the effect computed on the 5 videos with 13 or more clips. Put the video-level results in a table, not only in the text. State plainly that SiWild supports direction-of-effect claims at the video level, not p < 0.001.
**Severity**: Major
**Confidence**: 4 — core expertise: cluster resampling for ASR; sign-test figures computed from Table XIV per-video CERs

### W3: The stage-2 ablation does not isolate "conversational data"
**Problem**: Table III's two stage-2 rows add up exactly to the stage-2 total on every set (SiWild +0.3 − 3.2 = −2.9; Bank +0.5 − 2.8 = −2.3; SVAB −0.3 − 2.8 = −3.1). So "stage-2 data only" is stage 2 without the noise module minus stage 1, a one-order sequential decomposition, not a single-factor arm. That arm changes much more than the conversational data: 80 h of OpenSLR-52 replay, a further 20,000 updates with a new learning-rate schedule, filtering of parliament and podcast clips by stage-1 agreement, and 3.4 h of podcast labels produced by SPEAK-ASR. SPEAK-ASR is the strongest SiWild system and also drafted the SiWild pass-1 references. Learning SPEAK-ASR's transcription habits from those labels could lower CER against SPEAK-anchored references. The pass-1/pass-2 test cannot detect that, as the paper itself notes for shared anchoring. The limitations section lists distillation and the stage-1 filter separately but does not narrow the attribution.
**Evidence Anchor**: `text: Abstract "gain on SiWild comes from its conversational data"`
**Why it matters**: The abstract and §VII(i) attribute the SiWild gain to a specific cause. The design supports only "stage 2 without the noise module helps; the noise module adds nothing on SiWild."
**Suggestion**: Either run the missing arms (stage 2 with OpenSLR replay only, the same number of updates; stage 2 without the 3.4 h SPEAK-labelled podcast clips) or reword to "stage 2's data and continued training, not the noise module". Also report the stage-2 gain against pass-1 and pass-2 references separately, and check whether the stage-1-to-stage-2 change brings ours closer to SPEAK-ASR's own hypotheses (CER of ours against SPEAK-ASR output) by more than it brings ours closer to the references.
**Severity**: Major
**Confidence**: 4 — core expertise: ablation design; decomposition verified arithmetically from Table III

### W4: The word-model filter described in §IV is contradicted by Table XIII
**Problem**: §IV says every word-model sentence sharing a five-word run with a known test or validation transcript was removed. §V and Table XIII then report that the corpus contains 283 SA-B sentences verbatim and shares five-word runs with 1,308 SA-B clips, 16 of 100 Bank clips, 23 YouTube clips and 38 Omni clips (plus 8 SiWild clips, which is plausible if SiWild was built after the corpus). These overlap counts, which the released analyze.py reads from checks/lm_overlap.json, show that the filter was not applied as described for these sets. Only SA-B gets a clean subset. The Bank word-model gain (−3.3 points) and the paper's claim that the word model helps most on clean speech are computed on a set where 16% of clips share runs with the corpus.
**Evidence Anchor**: `text: §IV Word model "any sentence sharing a five-word run with a known test or validation transcript removed"`
**Why it matters**: The paper presents a contamination-aware comparison as a contribution. A methods statement about contamination control that the paper's own audit contradicts undermines that contribution and leaves the word-model gains on Bank, YouTube and Omni partly unaudited. Comparisons between systems that share the word model stay fair.
**Suggestion**: Correct §IV to describe the filter actually applied (which sets, when, and why SA-B, Bank, YouTube and Omni overlaps remain). Report "clean" CER for Bank, YouTube, Omni and SiWild, as for SA-B, or rebuild the word model with the stated filter applied to every evaluation set and report the change.
**Severity**: Major
**Confidence**: 5 — core expertise: contamination audits; cross-checked against analyze.py and Table XIII

### W5: The babble claim has no reported test and is asymmetric by design
**Problem**: The abstract and §VII(ii) call the model "the most robust in heavy held-out babble". Table II gives draw means with draw s.d. but no paired test. Using the released per-clip noise-curve outputs, I ran a paired bootstrap over the 100 Bank utterances (3 draws pooled per utterance). It gives ours + WM minus TriLinSL + WM = −6.0 points [−7.4, −4.6] at 0 dB babble, but −0.6 [−1.6, +0.4] at 5 dB. The 0 dB claim therefore holds at clip level, but only at 0 dB, on one speaker. The noise files are held out by file, but the noise types match stage-2 training for this model only. The comparison is in-distribution for ours and out-of-distribution for every baseline. §VI-C says so, but the abstract and conclusion do not.
**Evidence Anchor**: `text: Abstract "Under held-out 0 dB babble its error is 32.1%"`
**Why it matters**: The claim survives, but its scope (0 dB, one Bank speaker, noise types seen in training) is wider in the abstract than the evidence allows.
**Suggestion**: Add the paired test to Table VI. Scope the abstract and conclusion to "at 0 dB babble of training-matched type". If possible, add one babble source outside MUSAN.
**Severity**: Minor
**Confidence**: 4 — core expertise: noise-robustness evaluation; bootstrap recomputed from released results_lm_curve.json

### W6: "Without measurable loss" is an equivalence claim stated as non-significance
**Problem**: The int8 + WM rows have CIs that include zero (SiWild −0.3 [−0.7, +0.1]). Non-significance does not show equivalence, and no equivalence margin is stated. Greedy int8 does lose 1.1 points on SVAB [+0.2, +2.1].
**Evidence Anchor**: `text: Abstract "word model it runs on CPU in int8 without measurable loss"`
**Why it matters**: The intervals are in fact narrow, so a properly stated equivalence claim would likely hold. As written, it is a fallacy of absence of evidence.
**Suggestion**: State a margin (e.g., ±1 CER point) and report that the 95% CIs fall inside it on all three sets with the word model; keep the greedy SVAB loss visible.
**Severity**: Minor
**Confidence**: 5 — core expertise: equivalence testing

### W7: Unexplained count differences
**Problem**: §III reports 118 English tokens in SiWild, but the EN-recall captions use 116 words. The released code counts only Latin words of two or more letters for EN recall, so two single-letter tokens are dropped, but the paper never says so. §V also reports 1,308 SA-B clips sharing a five-word run, yet 9,292 − 1,308 = 7,984, not the 7,810 of SA-B clean. The difference is presumably 174 verbatim-matching clips with fewer than five words, since the released code excludes the union of both lists, which the reader cannot reconstruct.
**Evidence Anchor**: `table: Table V caption — "116 WORDS IN SIWILD" against §III "118 tokens"`
**Why it matters**: Neither changes a headline number, but both stop a reader from reproducing the counts from the text.
**Suggestion**: Define the EN-recall token rule in §V Metrics, and state that SA-B clean excludes 1,482 clips (five-word-run or verbatim match).
**Severity**: Minor
**Confidence**: 5 — verified against analyze.py and summary.json

### W8: Single annotator, and pass 2 shows the author's own hypothesis
**Problem**: The only annotator built one compared system. In pass 2 that system's hypothesis is shown among three anonymised options, and one pass-2 edit was reverted after re-listening. The pass-1 comparison (S3) shows no measurable advantage for the authors' model, but there is no agreement figure at all, even on a subsample.
**Evidence Anchor**: `text: §III Transcription "the annotator confirmed or corrected it"`
**Why it matters**: Reference quality sets the floor for every SiWild number. A small double-annotated subset would turn the stated limitation into a measured one.
**Suggestion**: Have a second native speaker transcribe 20–30 clips from scratch, without drafts. Report inter-annotator CER and each system's CER against the second annotator's references.
**Severity**: Minor
**Confidence**: 4 — core expertise: annotation-bias measurement

### W9: Single runs behind stage 1 and the ablation arms
**Problem**: Seeds were repeated only for the full stage 2. Stage 1, the no-noise-module arm and the 12-layer model each come from one run. The +0.3-point "real-noise module" null result on SiWild is a difference between single runs, while seed s.d. reaches 0.5 on some sets.
**Evidence Anchor**: `text: §VII Limitations "Stage 1 was trained once."`
**Why it matters**: The large babble effect (63.4 vs 36.1) is far beyond seed noise, but the small SiWild and clean-set differences in Table III are not clearly beyond it.
**Suggestion**: Repeat the no-noise-module arm with two more seeds, or describe the sub-point ablation differences as within run-to-run variation.
**Severity**: Minor
**Confidence**: 4 — core expertise: ablation design

### W10: "Halves" is stated without its interval
**Problem**: The halving claim (23.6% to 11.7%) is a point ratio. The video-level CI for the greedy fine-tuning gain is [−18.2, −5.2] points, so the lower bound is about a 22% relative reduction, not 50%.
**Evidence Anchor**: `text: Abstract "SiWild it halves the base model"`
**Why it matters**: The abstract states the point estimate without its uncertainty, on a 7-video set.
**Suggestion**: Add the interval or write "roughly halves (video-level 95% CI …)".
**Severity**: Minor
**Confidence**: 5 — direct read-off from §VI-A

### Detailed Comments

#### Research design
The design fits its questions: a new test set with no known overlap, plus public splits labelled by overlap. The weakest design element is the stage-2 decomposition (W3).

#### Sampling and data collection
The clip-cutting rule is fully specified and released. Keeping at most 17 clips per video bounds clustering, but the music rejections (46 of 48) leave two videos nearly empty, which drives W2.

#### Analysis methods
Pooled CER with one shared normaliser and paired bootstraps is appropriate. The problems are the multiplicity statement (W1), few-cluster inference (W2), missing tests for the noise-curve claims (W5) and the equivalence framing (W6).

#### Results integrity
Every number I checked in Tables I, III, VI and XIV matched the released summary.json, including the video-level CIs and LOVO values. The arithmetic receipts below cover the bounded checks.

#### Reproducibility
Strong: per-clip outputs, scripts, cut seeds, validation checks and determinism logs are all released.

### Questions for Authors
1. Which comparisons make up the "roughly 60"? Please list them, with the resampling level used for each.
2. When was the five-word-run filter applied, and against which test sets? Why do Bank, YouTube and Omni overlaps remain?
3. Can you report the stage-2 gain on SiWild against the pass-1 references, and the CER of ours against SPEAK-ASR's hypotheses for stage 1 and stage 2?

## Arithmetic Receipts

### AR1
procedure_id: grim
evidence_anchor: table: Table V — EN recall SiWild 50 for Ours + word model, caption 116 words
reported_inputs: proportion of reference English words spelled identically; N = 116 words; reported 50 (integer percent)
assumptions: binary per-word outcome and unweighted pooled share over the 116 words, as the caption defines; integer-percent rounding as printed
derivation: attainable values are k/116 x 100; 58/116 = 50.000; neighbours 57/116 = 49.138 and 59/116 = 50.862
derived_value_or_range: 50.000 (k = 58) lies in the rounding interval
rounding_interval: [49.5, 50.5)
nearest_achievable: 57/116 = 49.14, 58/116 = 50.00, 59/116 = 50.86
comparison_rule: reported value consistent if some k/116 x 100 rounds to it at integer precision
status: consistent

### AR2
procedure_id: grim
evidence_anchor: table: Table V — EN recall SVAB 75 for Ours + word model, caption 132 words
reported_inputs: proportion of reference English words spelled identically; N = 132 words; reported 75 (integer percent)
assumptions: binary per-word outcome and unweighted pooled share over the 132 words, as the caption defines; integer-percent rounding as printed
derivation: attainable values are k/132 x 100; 99/132 = 75.000; neighbours 98/132 = 74.242 and 100/132 = 75.758
derived_value_or_range: 75.000 (k = 99) lies in the rounding interval
rounding_interval: [74.5, 75.5)
nearest_achievable: 98/132 = 74.24, 99/132 = 75.00, 100/132 = 75.76
comparison_rule: reported value consistent if some k/132 x 100 rounds to it at integer precision
status: consistent

### AR3
procedure_id: p_from_test_statistic
evidence_anchor: text: §V Metrics "Differences use a paired bootstrap over clips"
reported_inputs: paired bootstrap over clips or videos, 10,000 resamples; reported p < 0.001 and individual p values (0.005, 0.108, 0.520, 0.382, 0.408, 0.121); no test statistic or df
assumptions: none beyond the paper's statement that p comes from a paired bootstrap
derivation: a bootstrap p has no closed-form test statistic and df from which it can be recomputed; the bounded procedure does not apply
derived_value_or_range: not derived
comparison_rule: recompute p from family, statistic and df; unavailable for resampling p values
tail_convention: unstated
status: not_computable
not_computable_reason: nonstandard_p_procedure
