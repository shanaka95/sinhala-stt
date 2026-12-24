contract_role: domain

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "Domain content is broadly accurate but has secondary problems"

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

criteria_binding_unavailable

### Manuscript Information
- **Title**: Sinhala Speech Recognition Beyond Read Speech: A Verified Noisy, Code-Switched Test Set and a Compact CTC Recogniser
- **Manuscript ID**: none (arXiv preprint, SCSE 2027 format, non-blind)
- **Review Date**: 2026-12-24
- **Review Round**: Round 1

### Reviewer Information
- **Reviewer Role**: Peer Reviewer 2 (Domain)
- **Reviewer Identity**: Senior researcher in low-resource and South Asian (Indic) speech recognition, specialising in fine-tuning self-supervised multilingual encoders (wav2vec 2.0 / XLS-R / MMS / w2v-BERT) and Whisper-family models, CTC decoding with n-gram language models, and efficient CPU and serverless deployment of ASR.
- **Review Focus**: Whether prior Sinhala and South Asian ASR resources and systems are represented accurately, whether the novelty claim for the test set is scoped correctly, whether the baselines are run under conditions the field would accept, and whether the domain explanations of anomalous results and the speed claims are correct.

### Overall Assessment
- **Recommendation**: Minor Revision
- **Confidence Score**: 4 (core expertise in low-resource and Indic ASR with SSL encoders, Whisper fine-tuning and CTC plus n-gram decoding; less depth on serverless pricing details)
- **Calibration Status**: `NOT_CALIBRATED`

Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing, or arbitration.

### Summary Assessment

The paper releases SiWild, a small, verified test set of noisy, partly code-switched Sinhala YouTube speech, compares 11 public Sinhala recognisers and the author's own on eight test sets with stated training overlap, and presents a 316M-parameter CTC recogniser fine-tuned from omniASR-CTC-300M. From a domain standpoint the paper is accurate on the points that matter most. The novelty claim for SiWild is hedged and scoped to sets that published systems have not trained on, and I found no prior Sinhala resource that meets all three conditions; the 2026 Sinhala ASR review it cites points to the same gap. The training-overlap accounting per system and per test set is better than common practice in this community. The paper also states plainly that a larger Whisper fine-tune is more accurate on SiWild, and that its code-switching lead comes mostly from spelling convention. The weaknesses are secondary. The script-blind CER is introduced without reference to the existing literature on code-switched ASR metrics. Related work leaves out the main spontaneous-speech Indic benchmark and recent robustness benchmarks. The Whisper baselines are denied the n-gram language model even though fusion methods for Whisper exist. One citation for layer distillation is not apt, the review's claim about code-switched corpora sits uneasily with the code-switched corpus the paper itself uses, and some terms (word model, memorisation, the CTC or sub-500M category) need tightening. None of these overturns a core claim, so I recommend minor revision.

### S1: Training-overlap accounting per system and test set
Table XIII states, for every test set, which systems are known or stated to have trained on its speakers, sentences or source videos, and Table I marks this with daggers. In a community where Hub models often report scores on overlapping or unnamed test sets, this is the correct and uncommon way to present prior systems, and it supports the paper's point that read-speech benchmarks alone misrank systems.
**Evidence Anchor**: table: Table XIII — "Overlap with training data" column for all seven test sets

### S2: Claims scoped honestly against stronger prior systems
The discussion states plainly what the evidence does not support, including that the SPEAK-ASR Whisper-medium fine-tune is more accurate on SiWild and that Qwen3-ASR and TriLinSL lead on SA-B. Prior systems are therefore not misrepresented to inflate the contribution.
**Evidence Anchor**: text: §VII "We do not claim to be the most accurate Sinhala recogniser"

### S3: Evidence-backed explanation of the base model's SA-B anomaly
The base CTC model's very high SA-B error is explained by script leakage, and the paper backs this with a measured share of outputs containing other Indic scripts. This fits the known behaviour of a language-agnostic multilingual CTC model with no language conditioning.
**Evidence Anchor**: text: §VI-B "81.8% of its SA-B outputs contain Bengali, Kannada or other Indic letters"

### S4: Hearing separated from spelling in the code-switching analysis
The script-blind analysis shows that most of the code-switching advantage disappears once script choice is neutralised. This is the right domain caution: in Sinhala–English code-switching, transliteration ambiguity is a known confound.
**Evidence Anchor**: text: §VI-E "Our code-switching lead is therefore mostly the spelling convention, not better hearing."

### W1: Script-blind CER not related to the code-switched ASR metric literature
**Problem**: The script-blind CER (consonant-skeleton mapping) and EN recall are introduced as new measures, with no reference to the existing work on evaluating code-switched ASR under transliteration and mixed-script ambiguity. That work includes transliteration-based WER and the benchmarking of code-switching metrics against human judgements.
**Evidence Anchor**: text: §V Metrics "A script-blind CER maps both texts to a consonant skeleton"
**Why it matters**: The paper shows that the reference spelling convention changes system rankings a great deal: CTC baselines on SVAB fall from about 40% to about 10%. Readers need to know how the proposed metric relates to established transliteration-aware metrics, and whether its conclusions would hold under them.
**Suggestion**: Cite and briefly position the metric against Hamed et al. (2022), "Benchmarking Evaluation Metrics for Code-Switching Automatic Speech Recognition" (arXiv:2211.16319), and the transliteration-based WER it reviews. State where a consonant skeleton departs from a transliteration-normalised CER, for example vowel-sign errors becoming invisible. Consider releasing a second, Sinhala-script reference variant for the English tokens so that others can score under either convention.
**Severity**: Minor
**Confidence**: 4 — core expertise: code-switched ASR evaluation; norm grounded in Hamed et al. 2022

### W2: Related work omits spontaneous-speech Indic and ASR robustness benchmarks
**Problem**: The framing is beyond read speech plus noise robustness, but related work cites only Vistaar for domain shift in Indic ASR. It does not cite IndicVoices (Javed et al., ACL Findings 2024), the main large spontaneous and conversational benchmark for South Asian languages, or robustness benchmarks such as Speech Robust Bench (Shah et al., ICLR 2025).
**Evidence Anchor**: absence: §II Related Work — expected citation of spontaneous/in-the-wild Indic ASR benchmarks and of general ASR robustness benchmarks; checked §I, §II, §VI-C, §VII and references [1]–[48]
**Why it matters**: The gap SiWild fills is specific to Sinhala, but readers in Indic ASR will want to see it set against how neighbouring languages moved from read to spontaneous evaluation. The held-out noise curve would also benefit from being placed against existing robustness protocols.
**Suggestion**: Add one or two sentences to §II with these references. The 6-page limit allows this if the hardware detail in §V is tightened.
**Severity**: Minor
**Confidence**: 4 — core expertise: Indic ASR benchmarks

### W3: Whisper baselines denied the language model although LM fusion for Whisper exists
**Problem**: The author's n-gram word model is given to the CTC baselines but not to the Whisper ones. The only check offered is beam search, and the paper concludes from it that greedy decoding does not handicap the Whisper baselines. Beam search without an external LM does not settle the LM asymmetry. Shallow fusion of n-gram and neural LMs with fine-tuned Whisper is documented to help in low-resource languages (de Zuazo et al., Whisper-LM, arXiv:2503.23542).
**Evidence Anchor**: text: §VI-D "so greedy decoding does not handicap the Whisper baselines"
**Why it matters**: The headline SiWild ranking would not change: SPEAK-ASR leads without an LM, and the Whisper-small models are far behind. The clean bank comparison can change, though. There ours with the word model (4.3) beats SPEAK-ASR greedy (6.0), while ours greedy (7.6) does not, so the claim that all systems other than the two CTC baselines are worse on bank depends on the asymmetry.
**Suggestion**: State the asymmetry explicitly as a limitation, and qualify the bank-set comparison with SPEAK-ASR, or report SPEAK-ASR with LM fusion on bank and SiWild.
**Severity**: Minor
**Confidence**: 4 — core expertise: CTC and encoder-decoder decoding with external LMs

### W4: Relayed review claim conflicts with the code-switched corpus the paper uses
**Problem**: The introduction relays the 2026 review's finding that no annotated Sinhala–English code-switched speech corpus was available. Yet §II, §IV and §V cite and train on an annotated code-switched corpus [21] (2025, with disjoint train and test speakers) and use its test split.
**Evidence Anchor**: text: §I "A 2026 review [2] found" and §II "small code-switched [21] and voice-agent [22] sets have appeared"
**Why it matters**: Read side by side, the two statements misstate the state of Sinhala resources. A reader cannot tell whether [21] is too small, unpublished, or read-only, and so cannot judge the gap SiWild fills.
**Suggestion**: Qualify the relayed claim (for example, "no peer-reviewed or documented corpus of spontaneous code-switched speech") and say in §II what [21] is: read speech, number of speakers, size.
**Severity**: Minor
**Confidence**: 5 — internal consistency check against the manuscript's own references

### W5: Distil-Whisper cited as the precedent for encoder layer distillation in a CTC model
**Problem**: Distil-Whisper [29] distils Whisper's decoder through pseudo-labelling. The paper's 12-layer variant prunes and distils encoder layers of a wav2vec-style CTC model. The apt precedent is layer-wise distillation of SSL speech encoders, such as DistilHuBERT (Chang, Yang and Lee, ICASSP 2022).
**Evidence Anchor**: text: §II "layer distillation [29] trades accuracy for speed"
**Why it matters**: A misattributed method citation weakens the reproducibility trail for the compact variant, one of the stated contributions.
**Suggestion**: Cite DistilHuBERT (or comparable encoder-pruning work) for the 12-layer variant, and keep [29] only where Whisper distillation is meant.
**Severity**: Minor
**Confidence**: 4 — core expertise: SSL encoder compression

### W6: The CTC or sub-500M category is defined to fit the result
**Problem**: The abstract and discussion headline the model as the most accurate CTC or sub-500M model. The CTC arm already includes the 606M TriLinSL model. The sub-500M arm adds only the three Whisper-small fine-tunes, which are far behind. The disjunction looks chosen so as to exclude the two stronger or comparable non-CTC models, both just above 500M parameters (764M and 782M as counted in Table I).
**Evidence Anchor**: text: Abstract "is the most accurate CTC or sub-500M model"
**Why it matters**: The category is not false, and the paper is open about SPEAK-ASR's lead. But the field does not use parameter count by itself as a standard grouping, and the most meaningful axis for the paper's deployment claim is cost or latency on CPU, which the paper already measures.
**Suggestion**: Replace the category with the claim the evidence supports most directly, for example the most accurate model that runs faster than real time on a laptop CPU. Alternatively state the most accurate CTC model, and drop the sub-500M arm.
**Severity**: Minor
**Confidence**: 3 — field convention judgement; no external norm source asserted

### W7: Nonstandard or overstated terminology
**Problem**: The n-gram LM is called a word model throughout. SA-B results for baselines that trained on its speakers and sentences are said to measure memorisation. The field's terms are n-gram language model (or word-level LM) and in-domain or test-set overlap. Memorisation is a stronger claim than overlap supports, because those systems also generalise across speakers.
**Evidence Anchor**: text: §V "SA-B thus measures memorisation for these baselines"
**Why it matters**: The domain reading of Table I depends on these terms, and adjacent-field readers may take word model to mean a lexicon or a word-piece model.
**Suggestion**: Use "4-gram word-level language model (LM)" at first mention and "LM" afterwards, and replace memorisation with "performance on training-overlapping data".
**Severity**: Minor
**Confidence**: 4 — core expertise: ASR terminology

### W8: CPU speed claim for Whisper limited to the runtimes tested
**Problem**: On the Apple M3, the Whisper baselines run on CPU with PyTorch fp32 or CTranslate2, while Qwen3 runs on the M3 GPU via MLX. Common optimised Whisper runtimes on Apple silicon (whisper.cpp with Metal, MLX Whisper) are not tested. The statement that Whisper is near or slower than real time on a laptop therefore holds only for the runtimes chosen.
**Evidence Anchor**: text: §VI-G "near or slower than real time (CTranslate2 int8 was slower still)"
**Why it matters**: The main structural argument (Sinhala needs about 10 times more Whisper tokens per word, so decoding is sequential and long) is sound and probably keeps the gap. But a laptop deployment claim is incomplete without the runtime most practitioners would use.
**Suggestion**: Either add one MLX or whisper.cpp run for SPEAK-ASR on the M3, or limit the sentence to "on CPU with the PyTorch and CTranslate2 runtimes".
**Severity**: Minor
**Confidence**: 3 — adjacent expertise: on-device ASR deployment

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D2 domain_accuracy: novelty claim for the test set | sprint contract D2; Card #3 focus 1 | MEETS | §II, Table XIII | Hedged, scoped to sets not trained on; no counter-example found | web search may miss very recent Hub datasets | yes: core claim |
| D2: representation of prior systems | sprint contract D2 | MEETS | Table I, Table XIII, §VII | Overlap disclosed per system; stronger baselines acknowledged | baselines' undisclosed data | yes |
| D2: literature coverage | sprint contract D2; Card #3 focus 1 | PARTLY_MEETS | W1, W2, W5 | Missing CS-metric and Indic spontaneous benchmarks; one misattributed method | 6-page limit | no: repairable by citation |
| D2: baseline run conditions | sprint contract D2; Card #3 focus 2 | PARTLY_MEETS | W3 | LM asymmetry only partly addressed; SiWild ranking robust, bank comparison not | no LM-fused Whisper run available | no |
| D2: terminology and categories | sprint contract D2 | PARTLY_MEETS | W6, W7 | Nonstandard terms and a fitted category | convention judgement | no |
| D2: explanations of anomalies | sprint contract D2; Card #3 focus 5 | MEETS | S3, §VI-B | Script leakage measured; overlap readings flagged as likely | SinhaSpeech data private | no |
| D2: speed and deployment claims | sprint contract D2; Card #3 focus 4 | PARTLY_MEETS | W8, Table X, Table XI | Lambda comparison is like-for-like int8; laptop claim runtime-limited | pricing not re-derived | no |

Calibration status: `NOT_CALIBRATED`. These judgements are not totalled or mapped to the recommendation. Recommendation rationale: no decision-bearing criterion fails, and every PARTLY_MEETS can be repaired by citation, qualification or one extra run.

### Detailed Comments

#### Literature Review
- **Reference date**: unknown. The manuscript states no submission or version date (the latest dates in it are a source-video upload on 21 December 2026 and "accessed December 2026"). Coverage date: 2026-12-24 (review date).
- **Coverage**: Sinhala history (HMM, LF-MMI, OpenSLR-52 correction), SSL encoders, Whisper, Omnilingual ASR, Qwen3-ASR, Vistaar, MUCS 2021, ASCEND and CS-FLEURS are cited and described correctly. I checked the CS-FLEURS description ("113 mostly synthetic language pairs") against the paper: of its 113 pairs, only 14 are read speech. Missing: code-switched metric literature (W1), IndicVoices and robustness benchmarks (W2), LM fusion for Whisper (W3), and encoder distillation (W5).
- **Integration quality**: Compact, with some synthesis. Each cited resource is tied to the gap.
- **Research gap argument**: Persuasive. It is supported by the cited 2026 review, which also reports that no peer-reviewed Sinhala system is evaluated on noisy speech.

#### Theoretical Framework
- **Appropriateness**: An empirical benchmark paper. The relevant framework is contamination-aware evaluation, and it is applied consistently.
- **Application depth**: Overlap is handled at the level of speakers, sentences, videos and LM five-gram runs. This is deeper than usual.
- **Alternative frameworks**: Multi-reference or transliteration-aware scoring for code-switching (W1).

#### Academic Argument Quality
- **Factual accuracy**: I checked the parameter bookkeeping. Removing about 10,170 head rows of width 1024 from the 326M base gives 315.6M, consistent with the paper. The Whisper 448-token decoder context and the roughly 23-s estimate at 10.4 tokens per word agree with typical Sinhala speaking rates. Reference [48] supports the general tokenizer disparity, not the 10.4 figure, which appears to be the author's own measurement; say so.
- **Argument logic**: The claims follow from the tables. The noise-robustness claim is limited correctly to familiar noise types.
- **Terminology precision**: See W6 and W7.

#### Contribution to the Field
- **Incremental contribution**: The first verified Sinhala test set of real noisy, partly code-switched speech held out from published systems; a contamination-aware comparison of public Sinhala systems; and a CPU-deployable CTC recogniser with documented ablations. Empirical and resource contribution.
- **Positioning**: Clear with respect to SinhalaASR-Bench, SPEAK-ASR YouTube and the code-switched and voice-agent sets.
- **Overclaiming**: Low overall. The main risk is the fitted category (W6).

#### Missing Key References
- Hamed et al., 2022, "Benchmarking Evaluation Metrics for Code-Switching Automatic Speech Recognition" (arXiv:2211.16319): code-switching metric context for W1.
- Javed et al., 2024, "IndicVoices: Towards building an Inclusive Multilingual Speech Dataset for Indian Languages" (ACL Findings; arXiv:2403.01926): spontaneous Indic benchmark for W2.
- Shah et al., 2025, "Speech Robust Bench: A Robustness Benchmark for Speech Recognition" (ICLR; arXiv:2403.07937): robustness benchmark for W2.
- de Zuazo et al., 2025, "Whisper-LM: Improving ASR Models with Language Models for Low-Resource Languages" (arXiv:2503.23542): LM fusion for Whisper, W3.
- Chang, Yang and Lee, 2022, "DistilHuBERT: Speech Representation Learning by Layer-wise Distillation of Hidden-unit BERT" (ICASSP): encoder distillation, W5.
- "Synthetic-to-Real Code-Switched ASR: A Spontaneous Nepali-English Podcast Benchmark" (arXiv:2610.30860, 2026): a South Asian real code-switched benchmark, useful as a parallel. May postdate the manuscript. Optional; not counted in any weakness.

#### Later Work the Authors May Want to Note
- None

~~~yaml suggested-references
- title: "Benchmarking Evaluation Metrics for Code-Switching Automatic Speech Recognition"
  authors: ["Hamed, I."]
  year: "2022"
  doi: null
  arxiv_id: "2211.16319"
- title: "IndicVoices: Towards building an Inclusive Multilingual Speech Dataset for Indian Languages"
  authors: ["Javed, T."]
  year: "2024"
  doi: null
  arxiv_id: "2403.01926"
- title: "Speech Robust Bench: A Robustness Benchmark For Speech Recognition"
  authors: ["Shah, M. A."]
  year: "2025"
  doi: null
  arxiv_id: "2403.07937"
- title: "Whisper-LM: Improving ASR Models with Language Models for Low-Resource Languages"
  authors: ["de Zuazo, X."]
  year: "2025"
  doi: null
  arxiv_id: "2503.23542"
- title: "DistilHuBERT: Speech Representation Learning by Layer-wise Distillation of Hidden-unit BERT"
  authors: ["Chang, H.-J.", "Yang, S.-w.", "Lee, H.-y."]
  year: "2022"
  doi: null
  arxiv_id: null
- title: "Synthetic-to-Real Code-Switched ASR: A Spontaneous Nepali-English Podcast Benchmark"
  authors: []
  year: "2026"
  doi: null
  arxiv_id: "2610.30860"
~~~

### Questions for Authors
1. Is the 10.4 tokens per Sinhala word figure your own measurement on SiWild with the Whisper tokenizer? If so, how were words counted, given the inconsistent word boundaries you note in §V?
2. What is the code-switched corpus [21]: read or spontaneous, how many speakers, and was it in the 2026 review's scope?
3. Would SPEAK-ASR with n-gram shallow fusion change the bank-set comparison with your model?
4. Did any other Sinhala Whisper or CTC fine-tunes on the Hub, beyond the 11 compared, meet your inclusion criteria? What were those criteria?

### Minor Issues

#### Language / Grammar
- §I: "FLEURS [3] has no public Sinhala split" suggests that a private one exists. If FLEURS simply does not include Sinhala, say so.

#### Citation Format
- [13] and [29] show broken author line wraps in the text layer; check the BibTeX author fields.
- [41] bundles three Hub models into one reference. Separate entries would make each easier to trace.

#### Figures and Tables
- Table I: Qwen3-ASR-0.6B is listed as 782M parameters. Explain the gap from the name (encoder plus LLM) in a footnote.

#### Layout
- None from the domain perspective.
