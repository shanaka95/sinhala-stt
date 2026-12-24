contract_role: perspective

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: warn
trigger: "the speaker sample is only partly described"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

criteria_binding_unavailable

### Perspective Review Report (Peer Reviewer 3)

**Reviewer Role**: Peer Reviewer 3 (Perspective: sociolinguistics and speech-data ethics)

**Reviewer Identity**: Sociolinguist specialising in Sinhala–English code-switching, Sinhala orthography and romanisation practices in digital text, with experience in the ethics and licensing of speech data collected from online video and in community-centred language-technology evaluation.

**Review Focus**: Whether the transcription convention and the script-blind metric are defensible as linguistic choices; whether SiWild's sample of speakers, registers and genres supports the "real" and "code-switched" labels; whether the release of other people's voices and the use of their recordings for training is handled in a way a speech-data ethics reader would accept; and who benefits and who is left out.

As an outsider to ASR engineering, I do not judge the model, the statistics or the deployment arithmetic; where my comments touch them, the methodology and domain seats should be preferred.

### Overall Recommendation
Major Revision

### Confidence Score
4

Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing, or arbitration.

### Calibration Status
`NOT_CALIBRATED`

### Criterion-Bound Judgements
| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D4 cross_disciplinary_relevance: definitions accessible to adjacent fields | Sprint contract reviewer/reviewer_full/v2, D4; Card #4 focus items 1 and 2 | PARTLY_MEETS | text: §VI-E; absence: §III (speakers, register) | The script convention is stated and its effect measured honestly, but "real", "code-switched" and "English word" are not defined against Sinhala speech and writing practice (diglossia, nativised loans, romanised Sinhala) | I have not listened to the clips | yes: drives the D4 warn |
| D4: interdisciplinary claims substantiated (speaker sample) | Card #4 focus item 2 | DOES_NOT_MEET | absence: §III, Tables XIII–XIV | No speaker count, gender, age, region or register is reported for SiWild; the only descriptors are channel and genre | Speaker facts may be recoverable from the released audio | yes: the main repair |
| D4: data-ethics statements | Card #4 focus item 3 | PARTLY_MEETS | text: Availability; table: Table XIV | Licence split is careful; consent, identifiability, bystanders and removal on request are not addressed | Legal analysis outside my competence | yes: Major, repairable |
| D4: evaluation settings vs claims about real users | Card #4 focus item 4 | PARTLY_MEETS | text: §VII, §VIII | Limits are stated in §VII but the conclusion's robustness claim drops the one-speaker caveat | none identified | no: Minor |
| D4: stakeholder scope | Card #4 focus item 5; Stakeholder Coverage | PARTLY_MEETS | text: §VI-E; text: Availability | Beneficiaries are asserted (Latin-script typists, search tools, CPU deployers); creators, bystanders, the annotator and users of Sinhala script or romanised Sinhala are not discussed | none identified | yes: feeds W4, W5, W9 |

### Summary Assessment
The manuscript releases SiWild, a small test set of noisy, partly code-switched Sinhala cut from YouTube, compares eleven public recognisers with an explicit account of training-data overlap, and presents a compact CTC recogniser. From a sociolinguistic and data-ethics viewpoint it is unusually candid: it measures how much its own code-switching advantage is a spelling convention, concedes that most of it is, and asks future Sinhala test sets to state their spelling conventions. That is a real contribution to how the field should talk about Sinhala benchmarks.

The weak point is the word "real". SiWild's claim to represent everyday Sinhala rests on seven videos and one annotator, with no description of who speaks (how many people, which region, gender, age), which register they use (Sinhala is strongly diglossic; a TV news bulletin and a party vlog are different varieties), or how nativised English loanwords are told apart from English words. Half of the clips containing English come from a single career talk. The ethics statement says speakers are not identified, but the sources table names the channels, one of them a personal name, and there is no consent discussion or removal route. These are repairable by description, re-framing and a takedown policy rather than new experiments, but they bear on the title's claims, so I signal Major Revision.

### S1: The code-switching advantage is honestly decomposed into hearing and spelling
The script-blind CER and the explicit conclusion that the lead on English words is a convention effect, not better recognition, is exactly the distinction a sociolinguist would ask for, and it is rarely made in code-switching ASR papers.
**Evidence Anchor**: text: §VI-E "Our code-switching lead is therefore mostly the spelling convention, not better hearing."

### S2: Licence-aware release that separates redistributable from non-redistributable audio
Releasing CC BY audio with attribution while giving only IDs, times and transcripts for the standard-licence news programme respects the difference between what may be redistributed and what may only be pointed to.
**Evidence Anchor**: text: §III "and for the standard-licence video only its ID, clip times and transcripts"

### S3: Per-source documentation that lets a community audit the test set
Each video's channel, genre, licence, upload date, kept clips, English-containing clips and per-video CER are listed, so readers can see exactly which sources drive the numbers (and, as W6 shows, find the concentrations).
**Evidence Anchor**: table: Table XIV — one row per source video with genre, licence, Kept, Latin and per-video CER

### S4: A field-level recommendation that transfers beyond this paper
The conclusion turns the spelling-convention finding into a general recommendation for Sinhala test sets, which is useful to anyone building speech or text resources for Sinhala, not only ASR developers.
**Evidence Anchor**: text: §VIII "Sinhala ASR needs test sets that are disjoint from common training data and that state their spelling conventions"

### S5: Practical reach for low-resource deployers
A model that runs faster than real time on a laptop CPU lowers the cost of Sinhala speech tools for small local developers and public-sector users who cannot rent GPUs; this is a concrete accessibility benefit.
**Evidence Anchor**: table: Table IV — ours 24-layer int8 + WM on M3 CPU, RTF 0.063

### W1: SiWild's speakers are not described
**Problem**: The test set is presented as real, everyday Sinhala, but the paper never says how many distinct speakers it contains or anything about them (gender, approximate age, region or dialect, first language, speaking style). Kept clips are also very uneven: three videos supply 51 of 82 clips, two supply three between them.
**Evidence Anchor**: absence: §III Sources and clips / Statistics and licence — expected a speaker count and a speaker description (gender, age band, region/dialect, register) for the 82 kept clips; checked §I, §III, §V Test sets, §VII Limitations, Availability, Table XIII, Table XIV, supplement Tables IV–V
**Why it matters**: Without a speaker description, "real-world" accuracy cannot be distinguished from accuracy on a handful of voices. Seven videos may be fewer than ten speakers, and the per-video CER spread (6.9 to 95.2 for the authors' model) shows that the sample matters.
**Suggestion**: Add a short speaker table (speaker ID per clip, perceived gender, age band, region where known, register), report CER per speaker or per register group, and soften "real" to "seven-source" or similar where the sample cannot support it. A datasheet or data statement for SiWild (see reading list) would cover this compactly.
**Severity**: Major
**Confidence**: 4 — core expertise: speech-corpus documentation and sociolinguistic sampling

### W2: Diglossia and register are not addressed
**Problem**: Sinhala has a well-documented split between literary (written) and colloquial (spoken) varieties, with different verb morphology and agreement. The paper frames its contribution as moving beyond read speech, but never says whether references transcribe colloquial forms as spoken or normalise them, nor what mix of registers SiWild holds (a TV news bulletin is close to the formal register; vlogs are colloquial). The word model is trained mostly on written web text and Wikipedia, which is literary Sinhala.
**Evidence Anchor**: absence: §III Transcription and §IV Word model — expected a statement of how colloquial versus literary Sinhala forms are transcribed, the register mix of SiWild, and the register of the word-model text; checked §I, §III, §IV, §V Metrics, §VI-E, §VII, Table XIII, Table XIV
**Why it matters**: The read/spontaneous gap in Sinhala is largely a register gap. Without knowing the register of references and training text, a reader cannot tell whether a system's errors on SiWild come from acoustics, from register mismatch, or from a word model that pulls colloquial forms toward written ones. It also affects comparisons, since systems trained on read OpenSLR-52 text are tested against colloquial references.
**Suggestion**: State the transcription rule for colloquial forms with one or two examples, label each clip's register (formal/colloquial/mixed), and report CER by register. One sentence in §VII on the word model's literary bias would help.
**Severity**: Major
**Confidence**: 4 — core expertise: Sinhala register variation

### W3: The rule for what counts as an "English word" is not given
**Problem**: The convention writes English words in Latin script, but Sinhala speech is full of long-nativised English loans that are routinely written in Sinhala script (for example words for bus, phone, class, office). The paper does not say how the annotator decided between an English word and a Sinhala loanword, or whether that decision was applied consistently.
**Evidence Anchor**: text: §III "English words are written in Latin script, numbers as spoken"
**Why it matters**: The paper shows that this convention drives the headline code-switching difference between systems, and EN recall's denominator depends on it. A loanword/code-switch boundary drawn by one annotator's intuition is a hidden variable in both CER and EN recall.
**Suggestion**: State the decision rule (for example: a dictionary test, a frequency or integration test of the kind used in borrowing research, or a list), release the list of the English tokens with their decision, and report how many tokens were borderline. Report EN recall with and without borderline items.
**Severity**: Major
**Confidence**: 4 — core expertise: code-switching versus borrowing in contact linguistics

### W4: The user-practice justification for the convention is asserted, not shown
**Problem**: The convention is defended by what users type and what search and English tools need, but no evidence is offered. Sri Lankan digital writing also includes Sinhala-script spellings of English loans and, very commonly, Sinhala written in Latin letters (romanised Sinhala, often called Singlish), which this convention does not serve.
**Evidence Anchor**: text: §VI-E "Latin-script English is what users type and what search and English tools need"
**Why it matters**: This sentence is the only argument that the convention is the right target for users, and it names the beneficiaries. Users who write in Sinhala script or romanised Sinhala are left out without mention.
**Suggestion**: Either cite evidence on Sinhala digital writing practice or soften to "useful for English-language downstream tools", and add one sentence on which user groups would prefer a different output script.
**Severity**: Minor
**Confidence**: 3 — adjacent expertise: digital orthography practices; I have no corpus figures at hand

### W5: Consent, identifiability and removal are not addressed for released voices
**Problem**: The ethics statement says speakers are not identified, yet the sources table lists video IDs and channel names, one of them a person's name, so most speakers are identifiable in one step. CC BY governs copyright, not the speakers' interests in their voices, and voice recordings are personal data in the author's jurisdiction. Vlog genres such as a city walk or a party vlog can include bystanders who did not publish anything themselves. No removal-on-request route is described.
**Evidence Anchor**: text: Availability "SiWild contains only speech its creators published; we do not identify speakers."
**Why it matters**: A test set of identifiable voices released for permanent benchmarking needs a stated basis that goes beyond the licence, and a way for a speaker to withdraw. This is where speech-data ethics reviewers and dataset hosts will look first.
**Suggestion**: Replace "we do not identify speakers" with an accurate statement, check kept clips for bystander speech and say whether any remains, add a contact and procedure for removal on request on the dataset card, and state the legal basis briefly (for example, publicly released CC BY content used for research). Consider notifying the channel owners.
**Severity**: Major
**Confidence**: 3 — core expertise: ethics of speech data from online video; legal detail is outside my competence

### W6: Code-switched clips in SiWild are concentrated in one source
**Problem**: Of the 34 kept clips containing English, 17 come from one career-talk video, so SiWild's code-switching evidence leans heavily on one source and probably one speaker.
**Evidence Anchor**: table: Table XIV — Jm2v8CZAuqQ row, Latin 17 of the 34 total
**Why it matters**: EN recall on SiWild and the "code-switched" label in the title rest largely on one speaker's code-switching style, which is not necessarily representative of conversational mixing elsewhere.
**Suggestion**: Report EN recall on SiWild with that video left out, and say in §VII that SiWild's code-switching comes mostly from one talk.
**Severity**: Minor
**Confidence**: 4 — core expertise: code-switching variation across speakers

### W7: Speech over music, cited as typical, is mostly excluded
**Problem**: The introduction motivates the work with Sinhala spoken over music, but 46 of 48 rejected candidates were rejected for music, so the condition is largely absent from SiWild.
**Evidence Anchor**: text: §III "and rejected 48 (46 for music)"
**Why it matters**: The test set represents speech that one annotator found transcribable, which is narrower than the everyday conditions the introduction describes.
**Suggestion**: Note this selection effect in §VII, or keep the music-rejected clips as an "unscored, hard" subset for future annotation.
**Severity**: Minor
**Confidence**: 4 — core expertise: corpus representativeness

### W8: Robustness claim generalises from one read-speech speaker
**Problem**: The conclusion states that the model is the most robust tested in heavy babble; that result comes from noise mixed into one speaker's read banking utterances (and one synthetic voice), as §VII acknowledges.
**Evidence Anchor**: text: §VIII "real-noise mixing makes it the most robust model we tested in heavy babble"
**Why it matters**: Readers outside ASR will take this as a claim about users in noisy places, which the evidence does not yet cover.
**Suggestion**: Add "on one read-speech speaker with held-out babble" to the conclusion sentence.
**Severity**: Minor
**Confidence**: 3 — adjacent expertise: evaluation design for user-facing claims

### W9: Creators whose recordings train the model are not considered as stakeholders
**Problem**: Stage 2 trains on clips from 46 standard-licence YouTube videos and on Hub sets with no licence tag. The research-only label addresses downstream use but not the interests of those creators, and the paper says nothing about them.
**Evidence Anchor**: text: Availability "the podcast clips are standard-licence videos we use for training only"
**Why it matters**: In a low-resource setting the same small community supplies the data and is the intended user; naming that relation, and any benefit or opt-out for creators, is part of a credible community-centred claim.
**Suggestion**: One or two sentences on the basis for training use, whether creators can opt out, and how the released model benefits the speaker community.
**Severity**: Minor
**Confidence**: 3 — core expertise: speech-data governance; legal detail outside my competence

### Detailed Comments

#### Assumption Audit
- **Explicit assumptions**: That Latin-script English is the right target output, and that a consonant skeleton separates hearing from spelling. The second is reasonable for English loans written in Sinhala letters; it will also forgive vowel errors in native words, so script-blind CER is a lower bound on hearing errors, not a pure measure of them. A sentence saying so would help.
- **Implicit assumptions**: That one native speaker's ear defines the correct transcript for all varieties; that YouTube speech with CC BY licences is a fair sample of everyday Sinhala (it over-represents people who publish online, often urban, younger and educated); that English is the only contact language worth marking (Tamil words also occur in Sinhala speech).
- **Paradigmatic assumptions**: Accuracy is treated as agreement with one reference string. Sociolinguistically, colloquial Sinhala allows several acceptable spellings for the same spoken form; a multi-reference or lenient-match analysis on a subset would show how much of the error is orthographic variation rather than misrecognition.

#### Cross-Disciplinary Connections
- **Parallel research**: Work on Sinhala diglossia and register variation (Gair; Paolillo) directly bears on W2. Contact-linguistics work on borrowing versus code-switching (Poplack; Myers-Scotton) gives tested criteria for W3. Studies of ASR disparities across speaker groups (Koenecke et al.) show why speaker description (W1) matters.
- **Borrowing opportunities**: Data statements and datasheets give a short, standard format for speaker, register and consent information.
- **Methodological borrowing**: A second annotator from a different region on a subset would give an agreement figure and expose dialect-specific transcription choices at low cost.

#### Practical Impact
- **Real-world application**: CPU and serverless deployment at low cost is valuable for Sri Lankan developers. Latin-script English output helps English-language downstream tools.
- **Implementation feasibility**: The research-only weights limit the stated deployment benefit; the paper should say this where it presents deployment results, not only in Availability.
- **Stakeholders**: Missing are the speakers in the test set and any bystanders, the YouTube creators whose recordings trained stage 2, the single annotator (who is also the author), and users who write in Sinhala script or romanised Sinhala.

#### Broader Implications
- **Ethical dimensions**: See W5 and W9.
- **Social impact**: A benchmark that rewards Latin-script English could, if widely adopted, push tool outputs away from Sinhala-script spellings of established loans. Stating the convention as one option among several (as the conclusion begins to do) limits that risk.
- **Future directions**: A larger multi-speaker, multi-register, multi-annotator set with documented consent; per-register and per-region error analysis; an output mode that respects nativised loans in Sinhala script.

### Cross-Disciplinary Reading Recommendations
- Gair, J. W. (1968). Sinhalese diglossia. Anthropological Linguistics. Classic account of the literary/colloquial split relevant to W2.
- Paolillo, J. C. (2000). Formalizing formality: An analysis of register variation in Sinhala. Journal of Linguistics. Quantitative register variation in Sinhala, relevant to labelling register per clip.
- Poplack, S. (1980). Sometimes I'll start a sentence in Spanish y termino en español: Toward a typology of code-switching. Linguistics. Criteria for separating switches from borrowings (W3).
- Myers-Scotton, C. (1993). Duelling Languages: Grammatical Structure in Codeswitching. Oxford: Clarendon Press. Framework for the loan/switch boundary (W3).
- Doğruöz, A. S., Sitaram, S., Bullock, B. E., and Toribio, A. J. (2021). A Survey of Code-switching: Linguistic and Social Perspectives for Language Technologies. ACL 2021. Bridges sociolinguistics and code-switching NLP.
- Bender, E. M., and Friedman, B. (2018). Data Statements for Natural Language Processing: Toward Mitigating System Bias and Enabling Better Science. TACL. Format for speaker and register description (W1, W2).
- Gebru, T., et al. (2021). Datasheets for Datasets. Communications of the ACM. Covers consent, removal and collection process (W5).
- Koenecke, A., et al. (2020). Racial disparities in automated speech recognition. PNAS. Shows why speaker composition of test sets matters (W1).
- [UNVERIFIED] Search lead: a sociolinguistic study of Sinhala–English code-mixing in Sri Lanka (I recall a doctoral thesis by C. D. Senaratne, around 2009); useful for W3 and W4 if located.

~~~yaml suggested-references
- title: "Sinhalese diglossia"
  authors: ["Gair, J. W."]
  year: "1968"
  doi: null
  arxiv_id: null
- title: "Formalizing formality: An analysis of register variation in Sinhala"
  authors: ["Paolillo, J. C."]
  year: "2000"
  doi: null
  arxiv_id: null
- title: "Sometimes I'll start a sentence in Spanish y termino en español: Toward a typology of code-switching"
  authors: ["Poplack, S."]
  year: "1980"
  doi: null
  arxiv_id: null
- title: "Duelling Languages: Grammatical Structure in Codeswitching"
  authors: ["Myers-Scotton, C."]
  year: "1993"
  doi: null
  arxiv_id: null
- title: "A Survey of Code-switching: Linguistic and Social Perspectives for Language Technologies"
  authors: ["Doğruöz, A. S.", "Sitaram, S.", "Bullock, B. E.", "Toribio, A. J."]
  year: "2021"
  doi: null
  arxiv_id: null
- title: "Data Statements for Natural Language Processing: Toward Mitigating System Bias and Enabling Better Science"
  authors: ["Bender, E. M.", "Friedman, B."]
  year: "2018"
  doi: "10.1162/tacl_a_00041"
  arxiv_id: null
- title: "Datasheets for Datasets"
  authors: ["Gebru, T."]
  year: "2021"
  doi: "10.1145/3458723"
  arxiv_id: "1803.09010"
- title: "Racial disparities in automated speech recognition"
  authors: ["Koenecke, A."]
  year: "2020"
  doi: "10.1073/pnas.1915768117"
  arxiv_id: null
~~~

### Questions for Authors
1. How many distinct speakers are in SiWild, and what is known about their gender, age band and region?
2. Were colloquial forms transcribed as spoken or normalised toward written Sinhala, and how were nativised English loans decided?
3. Do any kept clips contain speech from people other than the video's creator, and how would a speaker ask to be removed?
4. Is the annotator's home dialect likely to differ from that of the speakers, and was any clip checked by a second listener?

### Minor Issues
- Text layer: in the PDF, the Sinhala word in §VI-E renders correctly but extracts as "මැක්බ˘ක්" (a breve in place of the vowel sign), and the §I example extracts without its space; this affects copy-paste and search. Embedding a font with a proper ToUnicode map would fix it.
- §III gives 118 English tokens in SiWild while Tables V and VIII give 116 English words for EN recall; one sentence explaining the difference would help adjacent readers.
- "Partly code-switched" in the abstract could give the share (34 of 82 clips) so readers can calibrate it.
