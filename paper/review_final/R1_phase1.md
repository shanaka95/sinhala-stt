## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by the methodology seat): From a methodology-rigor standpoint, this asks whether the study design can answer the questions the paper poses, whether data are collected, split, filtered and handled without leakage, whether uncertainty and significance are estimated with procedures that respect how the evaluation data are grouped, and whether another researcher could rerun the pipeline and recover comparable numbers. For low-resource ASR this means the test-set construction, the transcription protocol, the training/evaluation separation, the metric definitions and normalisation, the resampling unit behind any interval, the treatment of multiple comparisons, the seed and run counts behind ablations, and the release of data, code and weights all meet the bar a speech-recognition peer reviewer would apply.

D2 (domain_accuracy, mandatory, owned by the domain seat): This asks whether the paper's claims agree with current evidence in its field, whether prior systems and corpora are described correctly, and whether domain terminology and reported results are free of factual error. Methodologically it matters to me only as context for whether baselines are fairly characterised; I do not score it.

D3 (argumentative_coherence, mandatory, owned by the devil's-advocate seat, also eligible for methodology): Through a methodology lens, this asks whether each headline claim is actually entailed by the evidence the design produced: whether the stated confidence matches the sample size and grouping, whether causal language about ablations is licensed by what was varied and held fixed, whether a claim silently depends on an unsupported premise (for example that one annotator's reference is neutral, or that a held-out condition is truly unseen), and whether the abstract, results and limitations say the same thing.

D4 (cross_disciplinary_relevance, high, owned by the perspective seat): This asks whether readers from adjacent fields can follow the framing, definitions and implications, and whether claims that reach into other disciplines are backed up. From a methodology view this touches only whether metric and design terms are defined clearly enough to be reused; I do not score it.

D5 (writing_and_structure, normal, owned by the Journal-Fit seat): This asks whether the manuscript is well organised and clearly written, with tables and figures of good quality and venue conventions followed. Methodologically, clear table captions and consistent counts help verification, but scoring belongs to the Journal-Fit seat.

D6 (venue_fit_and_contribution, mandatory, owned by the Journal-Fit seat): This asks whether the work suits the configured venue and contributes something original and significant to its readers. Methodological soundness feeds into whether a contribution is credible, but the venue-fit judgement is not mine to score, and no target criteria brief binds this run.

## Scoring Plan

### D1: methodology_rigor

dimension_id: D1
what_to_look_for: Test-set construction and transcription protocol (annotator count, drafting source, passes, adjudication); train/test separation and contamination audit for every evaluated set including any language-model text; metric definition and text normalisation applied identically to all systems; resampling unit for confidence intervals matched to the data's grouping (utterance versus recording/speaker) and where each interval is reported; explicit multiple-comparison accounting tied to the claims it protects; seed and run counts behind ablations and whether ablation arms vary one factor; internal consistency of clip, minute and token counts across text and tables; release of data, code, weights and evaluation scripts sufficient to reproduce the tables.
what_triggers_block: A headline result depends on an evaluation set with a documented but uncontrolled leakage path into training or decoding data; or confidence intervals for a headline claim are computed only at the utterance level when the evaluation data are clustered in a small number of recordings and no recording-level analysis is reported; or the reference transcripts come from a single annotator who also built a compared system and no bias check that could detect the resulting advantage is presented; or reported counts disagree across sections in a way that changes a headline number.
what_triggers_warn: Uncertainty, multiple-comparison or contamination procedures are present and broadly appropriate but under-specified (resampling unit, comparison family, or filter thresholds stated only in prose, or coverage of some evaluation sets unclear); or ablation conclusions rest on a single run of one stage; or minor count inconsistencies or missing reproducibility details that do not move a headline number.
what_triggers_fatal: Evidence that the test data used for a headline claim were included in training or tuning of the proposed system, or that reported metrics cannot have been produced by the described procedure (for example arithmetic that cannot be reconciled with the stated counts), so that the central empirical result is invalid rather than merely uncertain.

### D3: argumentative_coherence

dimension_id: D3
what_to_look_for: Each abstract and conclusion claim mapped to a specific table, test and confidence statement; claim strength (magnitude, superlative and equivalence claims) checked against interval width, sample size and clustering; causal wording about components checked against what the ablation varied and held fixed; premises the claims need (neutral reference, truly held-out conditions, comparable decoding for all systems) checked for explicit support; agreement between abstract, results and limitations sections.
what_triggers_block: A headline claim is stated at a confidence or generality the reported analysis does not support, such as a superiority or no-loss claim whose own interval or significance test is inconclusive at the recording level, or a causal attribution to one component when the design changed several factors at once, and the limitations section does not narrow the claim.
what_triggers_warn: Claims are directionally supported but worded more strongly than the evidence (unqualified superlatives, significance asserted without naming the test or comparison family), or an enabling premise is acknowledged only in the limitations rather than reflected in the claim itself.
what_triggers_fatal: The central thesis is contradicted by the paper's own reported results, for example the proposed system does not in fact outperform the baseline on the evaluation the abstract cites, so the core argument cannot stand under any rewording.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
