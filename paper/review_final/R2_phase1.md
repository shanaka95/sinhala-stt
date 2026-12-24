## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by the methodology seat): the study design, data handling, statistical reporting and reproducibility support must reach the level a speech-recognition peer reviewer expects. From a domain-accuracy standpoint I note that this dimension is about whether the experiments are built and reported soundly, not about whether the field's facts are right; I do not score it, and anything I see that belongs here I leave to the methodology seat.

D2 (domain_accuracy, mandatory, owned by me as the domain seat): every claim must agree with what the low-resource and Indic ASR evidence currently shows; prior systems, datasets and benchmarks must be described as they really are; and the terms of the field (error metrics, model families, decoding methods, code-switching, read versus spontaneous or in-the-wild speech) and any reported results must be stated without factual error. This is the one dimension I score. A misstatement that a core claim depends on is what can make it fail outright.

D3 (argumentative_coherence, mandatory, owned by the devil's advocate with the methodology seat also eligible): the central thesis must hang together, the evidence must carry the claims, no fallacy may undercut the main argument, and no premise a core claim relies on, including who gains, who pays and who is excluded, may be left unsupported. Domain facts feed this, but the judgement of internal logic belongs to other seats; I do not score it.

D4 (cross_disciplinary_relevance, high, owned by the perspective seat): framing, definitions and implications must be readable by people in neighbouring fields, and any claim that reaches into another discipline must be backed. From my side, field jargon that is used correctly can still fail this dimension if it is not made accessible; I do not score it.

D5 (writing_and_structure, normal, owned by the Journal-Fit seat): organisation, clarity, tables and figures, and the venue's format conventions. Correct domain content badly presented is a problem here, not under domain accuracy; I do not score it.

D6 (venue_fit_and_contribution, mandatory, owned by the Journal-Fit seat): the work must suit the configured venue and offer an original and significant contribution for its readers. Whether a novelty claim is factually correct against prior work is a domain-accuracy question I handle under D2; whether the contribution is significant enough for the venue is decided here, by another seat, and I do not score it.

## Scoring Plan

### D2: domain_accuracy
dimension_id: D2
what_to_look_for: Whether prior Sinhala and South Asian ASR datasets, benchmarks and models are described accurately and completely enough to support any novelty or first-of-its-kind claim; whether recent and foundational work on self-supervised multilingual encoders, Whisper-family models, CTC with n-gram language models, noisy and code-switched ASR evaluation, and efficient deployment is cited and correctly attributed as of the manuscript's coverage date; whether baseline systems are run under conditions the field would accept as standard and comparable, or any differences in decoding, language-model access, precision or runtime are disclosed and accounted for in the claims; whether metrics (WER, CER, normalisation choices), model-size categories and terms such as code-switching and in-the-wild speech are used in line with field convention; and whether explanations offered for unexpected baseline results are consistent with known model behaviour or clearly marked as conjecture.
what_triggers_block: A core claim (novelty of the test set, accuracy ranking of the recogniser, or speed and cost advantage) rests on a misrepresentation of prior work, an omitted directly competing resource or system that existed before the coverage date, or a baseline comparison whose unequal conditions would plausibly change the ranking and are not disclosed or bounded, but the claim can be repaired by rescoping, adding the missing comparison or correcting the description.
what_triggers_warn: Domain content is broadly accurate but has secondary problems: missing or secondhand citations for non-central points, imprecise or nonstandard terminology, a comparison condition that is disclosed yet not discussed for its effect, an explanation of an anomalous baseline result offered as fact without supporting evidence, or a performance category defined so narrowly that its significance for the field is overstated without being false.
what_triggers_fatal: The central contribution is factually false against domain evidence available before the coverage date, for example the claimed gap is already filled by an existing resource or system covering the same conditions, or a headline result depends on a factual error about a metric, dataset or prior system such that no rescoping preserves the core claim.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
