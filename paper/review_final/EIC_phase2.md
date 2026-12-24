contract_role: eic
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: warn
trigger: "isolated body claims rely on appendix-only tables"

### D6: venue_fit_and_contribution
score: block
trigger: "headline claims in the title, abstract or conclusion overstate what the reported results support"
block_class: repairable

## Review Body

criteria_binding_unavailable

### Reviewer Identity
Senior speech-and-language-technology researcher with editorial and area-chair experience for low-resource-language ASR, reviewing for the dispatch target: an arXiv preprint (cs.CL / eess.AS) in SCSE 2027 six-page IEEE format, non-blind. No venue criteria brief was supplied, so readiness and positioning are judged field-generally; no SCSE-specific page, appendix or review-form rule is applied.

### Overall Recommendation
Major Revision (preliminary signal for the synthesizer). It follows from the one D6 block, which is repairable: the abstract states the held-out-babble result more broadly than the tested systems support. Most of the remaining work is rewording, disclosure and tidying of the appendix and supplement. No new experiments are needed unless the authors choose to widen the noise test rather than narrow the claim.

### Confidence Score
4. ASR evaluation, benchmark design and venue positioning are within my core competence. Bootstrap detail, Sinhala orthography and Lambda cost arithmetic are outside my seat and were not checked in depth. Confidence is a scope disclosure only.

### Calibration Status
`NOT_CALIBRATED`

### Criterion-Bound Judgements
| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D5 writing_and_structure | contract reviewer/reviewer_full/v2 | PARTLY_MEETS | W3, W4, W5, W6, W7, W8 | Clear structure and honest prose, but some body claims point to appendix-only tables, the supplement duplicates the appendix under clashing table numbers, and there are small count and label inconsistencies | Venue appendix policy unknown (`criteria_binding_unavailable`) | yes: sets D5 to warn |
| D6 venue_fit_and_contribution | contract reviewer/reviewer_full/v2 | PARTLY_MEETS | W1, W2, W9, W10, S1, S2, S5 | In scope, original and significant for low-resource ASR; one abstract-level robustness claim is broader than the subset of systems actually tested in noise | Venue scope judged field-generally | yes: sets D6 to block (repairable) |
| Card focus 1: three contributions supported and weighted consistently | Card #1 | MEETS | S2, S3, S5 | Test set, contamination-aware comparison and recogniser are each delivered in the body | none identified | no |
| Card focus 2: mixed-results framing carried from abstract to conclusion | Card #1 | PARTLY_MEETS | W1, W9, S1 | Framing is honest overall; the babble claim and the dropped clean-speech result are the exceptions | none identified | yes: feeds D6 |
| Card focus 3: body fits six pages; appendix and supplement relationship | Card #1 | PARTLY_MEETS | W3, W4, W5 | Body plus references fit pp. 1–6; appendix and supplement duplicate each other | Page rules for appendices unknown | yes: feeds D5 |
| Card focus 4: significance argued from cited evidence | Card #1 | MEETS | S5 | The measurement gap is argued from [2] and the state of public test sets | [2] and the FLEURS statement were not checked against the sources | no |

These judgements are not totalled, weighted or mapped mechanically to the recommendation.

### Summary Assessment
The paper releases SiWild, a small, two-pass-verified test set of real, noisy, partly code-switched Sinhala YouTube speech. It uses SiWild and seven other sets to compare 11 public recognisers with the author's own 316M-parameter CTC model, stating each system's training overlap with each test set. It then reports the recogniser's ablations, int8 CPU build and serverless deployment. For cs.CL and eess.AS readers the contribution is clear and timely: a measurement resource for an under-served language, plus a careful demonstration that read-speech benchmarks rank Sinhala systems differently from real speech. The paper is unusually candid. It says plainly that a larger Whisper fine-tune beats its model on SiWild, that its code-switching lead is mostly a spelling convention, and what the evidence does not support. These are real editorial strengths. The main problem is one abstract-level claim: the "best other system" in held-out 0 dB babble is the best of only four public systems run under noise. The Qwen3-ASR, kasunw, omniASR-CTC-1B and Whisper-small models were not run, and neither the abstract nor the body says which systems were. A smaller point is that the abstract does not say the noise types match training. On structure, the six-page body is tight and readable. However, several body claims rest on appendix-only tables, and the separate supplement repeats Appendix A under a second, clashing Table I–X numbering. These are repairable. With the claim narrowed (or the test widened) and the appendix and supplement relationship cleaned up, this would be a solid preprint and a reasonable short-paper submission.

### S1: Explicit statement of what the evidence does not support
The Discussion separates supported claims from unsupported ones and names the systems that beat the author's model, which protects readers from over-reading the headline.
**Evidence Anchor**: text: §VII "We do not claim to be the most accurate Sinhala recogniser"

### S2: Training overlap made visible in the main results table
Table I splits independent sets from public test splits and marks known (†) and likely (‡) overlap per cell, and the paper adds an SA-B clean column for its own word-model overlap. This makes the contamination-aware comparison usable at a glance and is the paper's most transferable methodological contribution.
**Evidence Anchor**: table: Table I — † and ‡ marks on SA-B and YouTube cells and the SA-B clean column

### S3: Self-critical analysis of the code-switching result
Rather than claim better English recognition, the paper shows with a script-blind metric that its lead comes from spelling convention, and argues separately why the convention still matters.
**Evidence Anchor**: text: §VI-E "Our code-switching lead is therefore mostly the spelling convention, not better hearing."

### S4: Release supports reuse and checking
Test set, per-clip outputs, table-generating scripts, training code and models are released with stated licence limits, which suits an arXiv resource paper.
**Evidence Anchor**: text: Availability "the scripts that regenerate every table"

### S5: Original resource that fills a stated gap
SiWild combines real background noise, code-switching and verified transcripts in a set that no compared system is known to have trained on. The paper argues that no prior Sinhala set combines all three.
**Evidence Anchor**: dataset: SiWild — 82 clips from seven videos, two-pass transcription, no known training overlap (Table XIII)

### W1: Abstract's held-out-babble claim is broader than the systems tested
The abstract reports 32.1% "against 38.0% for the best other system". The Discussion says "the most robust in heavy held-out babble". Readers will take both as covering all 11 public recognisers. But Table II and its full version (Table VII) run only four public systems under noise: SPEAK-ASR, janiduchamika XLS-R (with and without the word model), TriLinSL with the word model, and the base model. Qwen3-ASR, which is closest to the author's model on code-switched SVAB, is not run, and neither are kasunw, omniASR-CTC-1B, omniASR-LLM-300M or the Whisper-small models. The body never says which systems were run under noise or why. The Conclusion scopes the claim correctly ("the most robust model we tested"), so the abstract and the Discussion are out of step with it.
**Why it matters**: This is one of the abstract's headline claims about the recogniser. As written, it implies a comparison the paper did not run.
**Suggestion**: Either qualify the abstract and §VII(ii) ("best of the four public systems tested in noise") and name the subset and the reason for choosing it in §V, or run the remaining systems through the noise curve.
**Severity**: Major
**Evidence Anchor**: text: Abstract "Under held-out 0 dB babble its error is 32.1% against 38.0% for the best other system"
**Confidence**: 5 — direct comparison of abstract against Table II, Table VII and §V

### W2: Abstract omits that the held-out noise is of trained-on types and bank speech only
§VI-C says the noise files are new but of the same types as stage-2 training, and that SiWild is the only test with unseen acoustics. The abstract presents "held-out 0 dB babble" robustness and attributes it to noise mixing without this qualifier or the bank-speech scope.
**Why it matters**: A non-specialist reader of the abstract will read the result as general robustness to unseen noise.
**Suggestion**: Add "bank speech, noise types seen in training" or similar to the abstract sentence.
**Severity**: Minor
**Evidence Anchor**: text: §VI-C "so this curve measures robustness to familiar noise"
**Confidence**: 4 — abstract and §VI-C read side by side

### W3: Body claims that can only be checked in appendix tables
Several body statements can only be checked in Appendix A, including the per-video SPEAK-ASR lead (Table XIV), the script-blind CER that supports an abstract claim (Table VIII), the test-set overlap summary (Table XIII), the Lambda and segmenting results (Tables XI, XII) and the deployment details (Table X). The body quotes the key numbers in the text, so it stays readable. Two points still matter. First, Table XIV shows that two of the seven videos contribute two clips and one clip, which bears on how strong "six of the seven videos" sounds. Second, if the venue does not review appendices, the evidence for those claims is out of reach.
**Why it matters**: The weight of some claims depends on material a page-limited reader may never see.
**Suggestion**: Bring the clip counts into the "six of seven" sentence, fold a two-column script-blind result into Table I or the text, and check the venue's appendix policy.
**Severity**: Minor
**Evidence Anchor**: text: §VI-A "Its lead holds in six of the seven videos (Table XIV in the appendix)"
**Confidence**: 4 — body and appendix cross-read; venue rules not available

### W4: Supplement duplicates Appendix A under clashing table numbers
The separate supplement contains the same ten tables as Appendix A (Tables V–XIV), renumbered Table I–X. The body then points readers to "the supplement" for intervals, beam search, seed rows and WER, although those are also in Appendix Table V–VI. Supplement "Table I" is not paper Table I.
**Why it matters**: Two copies under two numbering schemes invite cross-reference errors and confuse readers about which file is authoritative.
**Suggestion**: Keep one location: either drop the supplement for the arXiv version or drop Appendix A and keep the supplement, number its tables S1–S10, and point the body to one place.
**Severity**: Minor
**Evidence Anchor**: text: Availability "a supplement with the full tables"
**Confidence**: 5 — both files compared table by table

### W5: Near-empty appendix page
Page 7 carries only the Appendix A heading and one sentence; all tables start on page 8.
**Why it matters**: It adds a page and looks unfinished in a twelve-page PDF.
**Suggestion**: Let the first appendix table float onto page 7 or move the sentence into the first table caption.
**Severity**: Minor
**Evidence Anchor**: text: Appendix A, p. 7 "nothing is typed by hand."
**Confidence**: 5 — page image inspected

### W6: Undefined column labels in Table II
The column headers N0, M0, B5 and B0 are not defined in the caption. A reader has to infer noise, music or babble plus SNR.
**Why it matters**: Table II carries the robustness headline.
**Suggestion**: Add "N/M/B = noise/music/babble; digit = SNR in dB" to the caption.
**Severity**: Minor
**Evidence Anchor**: table: Table II — column headers N0, M0, B5, B0
**Confidence**: 5 — caption read directly

### W7: English-token count differs between §III and the appendix
§III reports 118 English tokens in SiWild. The Table V caption (and supplement Table I) says EN recall is computed over 116 English words in SiWild. The difference may be legitimate (for example, tokens removed by normalisation), but it is not explained.
**Why it matters**: Small unexplained mismatches undercut the stated "nothing is typed by hand" provenance.
**Suggestion**: Reconcile the two counts or state why they differ.
**Severity**: Minor
**Evidence Anchor**: text: §III "34 contain English words (118 tokens)"
**Confidence**: 4 — two stated counts compared

### W8: Stated bank-speech gap does not match the displayed cells
§VI-A says janiduchamika XLS-R with the word model is 1.0 points better than the author's model on bank speech. Table I shows 4.3 against 3.2, a 1.1-point gap. Rounding of unrounded values may explain this.
**Why it matters**: Readers check text numbers against the table first.
**Suggestion**: Quote the difference from the paired analysis consistently, or note that it is computed before rounding.
**Severity**: Minor
**Evidence Anchor**: table: Table I — Bank column, Ours + word model 4.3 vs janiduchamika XLS-R + WM 3.2
**Confidence**: 3 — rounding could account for it

### W9: Conclusion drops one of the three announced mixed results
The Introduction announces three mixed results: best CTC and sub-500M model on SiWild, a Whisper fine-tune better there, and a CTC baseline with the word model better on clean read speech. The Conclusion keeps the Whisper result but omits the clean-read-speech one.
**Why it matters**: The take-away message is slightly more favourable than the announced framing.
**Suggestion**: Add one clause to the Conclusion about clean read speech.
**Severity**: Minor
**Evidence Anchor**: text: §VIII "while that larger Whisper fine-tune remains more accurate on SiWild"
**Confidence**: 4 — Introduction and Conclusion compared

### W10: The strongest contamination guarantee is the part of SiWild that cannot be redistributed
The only video uploaded after every baseline was released is the standard-licence news programme. Its 17 clips (21% of SiWild) are released only as video ID, times and transcript, so reproducing those scores depends on the video staying online.
**Why it matters**: The resource is a central contribution, and its most contamination-proof part is also its most fragile.
**Suggestion**: State this trade-off in Limitations and consider reporting SiWild scores on the 65 redistributable clips alongside the full set.
**Severity**: Minor
**Evidence Anchor**: text: Availability "clips are given as video ID, times and transcript"
**Confidence**: 4 — §III, Table XIV and Availability cross-read

### Detailed Comments

#### Journal Fit
Squarely in scope for cs.CL and eess.AS: low-resource ASR evaluation, a new test resource and an efficient recogniser. The six-page IEEE body with references fits pages 1–6. The appendix and supplement are the only format questions, and the venue's rules on them are unknown.

#### Originality
The novelty is mainly the resource and the contamination-aware comparison. The recogniser is a well-executed fine-tune of an existing encoder rather than a new method, and the paper does not oversell it.

#### Significance
Useful to anyone building or choosing a Sinhala recogniser. The general lesson, that read-speech benchmarks mislead for real speech, transfers to other low-resource languages.

#### Structural Coherence
Title, abstract, introduction and conclusion agree on the three contributions. The exceptions are W1, W2 and W9.

#### Title & Abstract
The title leads with the test set, which matches where the originality lies. The abstract is dense but complete apart from W1 and W2.

#### Conclusion
Answers the measurement question and gives a concrete next step (multi-annotator real-world sets). See W9.

### Questions for Authors
1. Why were only four public systems run under held-out noise, and would Qwen3-ASR change the babble ranking?
2. Does the venue review appendices? If not, which appendix results must move into the body?
3. Which file is authoritative for the full tables, Appendix A or the supplement?

### Minor Issues
- Abbreviation load (SA-B, CS, SVAB, WM, Omni, RTF, EN recall) is high for a non-specialist reader. A one-line key in §V would help.
- Page 2 has a visibly stretched justified line at the start of the "Systems." paragraph.
