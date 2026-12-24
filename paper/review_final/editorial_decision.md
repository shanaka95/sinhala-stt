# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

Current runtime boundary: this package is not upgraded from a candidate or prose-named profile. `PROFILE_MEASURED` is unavailable until a closed profile artifact and replay validator bind the target fields to the completed panel's `execution_topology_sha256`.

## Manuscript Information

- **Title**: Sinhala Speech Recognition Beyond Read Speech: A Verified Noisy, Code-Switched Test Set and a Compact CTC Recogniser
- **Manuscript ID**: none (arXiv preprint, SCSE 2027 six-page IEEE format, non-blind)
- **Submission Date**: not stated
- **Decision Date**: 2026-12-24
- **Review Round**: Round 1
- **Mode / contract**: `reviewer_full`, `reviewer/reviewer_full/v2` (v3.6.2 Sprint Contract), panel_size 5
- **Criteria binding**: unbound run. All five cards disclose `criteria_binding_unavailable`. No venue-alignment claim is made in this package.

## Review Panel Provenance (#540/#740)

- **Typed artifact**: `review_panel_provenance.json` (same folder); Schema 6 carrier `review_panel_provenance_carrier.json`
- **Artifact SHA-256**: `9a159b6e2d5642788fad7c578b836ef4318c0f31f021e54080ec280ab732a5c5`
- **Panel ID**: `sinhala-stt-review-final-round-1`
- **Normalized manifest SHA-256**: `b54ddb59647f789f80780b0d2cd5ce28e5d77499b61d0babf5f2cfdaa1b4e4e3`
- **Execution topology SHA-256**: `faad655149495f7ff348307eebb465ceca024bf250dfd4acc4b6095841a004d7`
- **Fresh-context scope**: `within_panel_attempt_only`. This does not compare retries or earlier rounds.
- **Validation**: `review_panel_provenance.py validate` gave PASS (deterministic replay). `validate-carrier --artifact-root review_final/` gave PASS (raw-byte digest, replay, manifest and topology digests, scope and six axes).

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model | separate-subagent-invocation-eic | false | anthropic-claude | same-provider-unnamed | null |
| R1 | methodology | model | separate-subagent-invocation-r1 | false | anthropic-claude | same-provider-unnamed | null |
| R2 | domain | model | separate-subagent-invocation-r2 | false | anthropic-claude | same-provider-unnamed | null |
| R3 | perspective | model | separate-subagent-invocation-r3 | false | anthropic-claude | same-provider-unnamed | null |
| DA | da | model | separate-subagent-invocation-da | false | anthropic-claude | same-provider-unnamed | null |

| Provenance axis | Status |
|---|---|
| Role-separated | true |
| Within-panel invocation-context separation | true |
| Blind to peer outputs | true |
| Model-family distinct | false |
| Provider distinct | false |
| Human-reviewer distinct | false |

- **Binary independence claim**: not computed. Role diversity proves only `role_separated`. The panel is not described as independent.
- **Correlated-error disclosure**: All model-executed review seats used one model family; role separation does not remove correlated-error risk.
- **Recorded execution facts (dispatcher-reported; nothing else is inferred)**:
  - All five seats and this synthesizer ran as separate subagent invocations of one model family (Anthropic Claude, model `claude-opus-5-5`) through the same provider.
  - The provider's name was not given. It is recorded as one shared placeholder ID because only its sameness was reported.
  - Each seat had a fresh invocation context. The context IDs are labels this synthesizer assigned to those separately reported invocations, not system-issued IDs.
  - Phase 1 was written without manuscript access. Phase 2 continued in the same invocation context.
  - No seat was given another seat's output.
  - **Disclosure:** the DA seat also read the author's earlier internal review notes (`paper/reviews.md`). These are not seat outputs, so `peer_outputs_visible` stays false, but the DA's view may have been shaped by them.
  - Accountable human: the manuscript's author ran the session. There was no independent human reviewer.
  - No cross-model track was active (`ARS_CROSS_MODEL` not set), so no cross-model decision check was run.

## Mechanical Synthesis (v3.6.2 Sprint Contract)

**Pre-check.** Five usable Phase 2 cards (EIC, R1, R2, R3, DA) passed `check_phase_conformance.py`, so panel cardinality is 5/5. The run is unbound, and all five cards disclose `criteria_binding_unavailable`.

**Step 1: Role-scoped scoring matrix.** Only assessed scores from eligible roles count.

| Dim | Priority | Eligible roles | Assessed eligible scores | Verdict (worst) |
|---|---|---|---|---|
| D1 methodology_rigor | mandatory | methodology | R1 warn | warn |
| D2 domain_accuracy | mandatory | domain | R2 warn | warn |
| D3 argumentative_coherence | mandatory | da, methodology | DA block (repairable); R1 warn | block |
| D4 cross_disciplinary_relevance | high | perspective | R3 warn | warn |
| D5 writing_and_structure | normal | eic | EIC warn | warn |
| D6 venue_fit_and_contribution | mandatory | eic | EIC block (repairable) | block |

No fatal block was declared, and no dimension is unassessed.

**Step 2: Failure conditions.**

| Condition | Severity | Quantifier | Expression | Evaluation | Fired |
|---|---|---|---|---|---|
| F1 | 95 | any | any mandatory dimension has a fatal block | no `block_class: fatal` on any seat | no |
| F2 | 90 | any | any mandatory dimension scores 'block' | D3 (DA) and D6 (EIC) are block | yes |
| F3 | 70 | majority | two or more mandatory dimensions score 'warn' or worse | D1 1/1, D2 1/1, D3 2/2, D6 1/1 warn-or-worse, so 4 mandatory dimensions qualify | yes |
| F4 | 60 | any | any high-priority dimension scores 'block' | D4 is warn | no |
| F5 | 40 | any | any dimension scores 'warn' or worse | all six dimensions | yes |
| F0 | 10 | all | every dimension scores 'pass' | no | no |

**Step 3: Precedence.** F2 has the highest severity (90) among the fired conditions, so its action applies. The decision would be the same without the DA seat: the EIC's repairable D6 block alone fires F2.

```text
dimension_verdicts: [D1=warn, D2=warn, D3=block, D4=warn, D5=warn, D6=block]
fired_conditions: [F2, F3, F5]
da_critical_adjudications: [C1=VALIDATED]
editorial_decision=major_revision
```

The decision is not Accept, so no `DA-CRITICAL-VS-ACCEPT` marker is needed.

**§8.1 recomputation.** `scripts/check_panel_synthesis.py --contract shared/contracts/reviewer/full.json` was run on the five Phase 2 cards (`--roles eic,methodology,domain,perspective,da`) and this package. Result: `PANEL-SYNTHESIS: PASS` (exit 0).

---

## Part 1: Editorial Decision Letter

Dear Author,

Thank you for submitting "Sinhala Speech Recognition Beyond Read Speech: A Verified Noisy, Code-Switched Test Set and a Compact CTC Recogniser". Five role-separated review seats reviewed the manuscript: a Journal-Fit Reviewer, three peer reviewers (methodology, domain, and sociolinguistics/data ethics) and a Devil's Advocate. Their execution provenance is reported above. It is not reduced to a binary independence claim: all seats are one model family, and a single person (you) ran the session.

### Decision: Major Revision

No finding was judged fatal. The decision comes mechanically from two repairable blocks on mandatory dimensions:

- **D6 (Journal-Fit Reviewer):** the abstract's held-out-babble claim compares against only the subset of public systems that were run under noise.
- **D3 (Devil's Advocate, adjudicated VALIDATED below):** the "most accurate CTC or sub-500M model on real noisy speech" claim rests on the English-in-Latin-script convention.

Both can be fixed by re-scoping the claims and re-analysing released outputs; no new experiments are required. The revised manuscript will be re-reviewed.

### Blocking Issues (immutable source order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| R1 | The "best other system" babble comparison covers only the public systems run under noise | EIC (DA-corroborated, M1a) | `text: Abstract "Under held-out 0 dB babble its error is 32.1% against 38.0% for the best other system"` | REV-01 |
| R12 | The SiWild CTC/sub-500M lead disappears on the 48 English-free clips | DA C1 (VALIDATED) | `text: §VII "accurate CTC or sub-500M recogniser on real noisy speech"` | REV-DA-C1 |

### DA-CRITICAL Adjudication

**C1: VALIDATED.**

- **DA's argument.** On the 48 SiWild clips with no English words, ours with the word model scores 9.0% CER and janiduchamika XLS-R with the same word model scores 8.9%. The difference is +0.1 points (95% clip CI [-1.5, +1.7], p = 0.93; video-level CI [-0.7, +1.7]). On the 34 clips that contain English, the scores are 15.4% and 31.4%. So the whole 6.8-point SiWild lead behind "most accurate CTC or sub-500M model" comes from clips whose references write English in Latin script, which the CTC baselines never output. §VI-E draws exactly this inference for SVAB ("not better hearing"), but the paper does not apply it to SiWild.
- **Verification (read-only).** I re-ran the DA's analysis on the released per-clip outputs in `eval/results/`, using the paper's own `norm.py` and the `boot`/`boot_video` code in `analyze.py` (second-pass references, 82 clips, of which 48 have no English and 34 have English). It reproduces every DA number:
  - English-free clips: 9.0 vs 8.9, +0.10 [-1.50, +1.73], p = 0.927; video-level [-0.67, +1.70], p = 0.77.
  - English clips: 15.4 vs 31.4.
  - The paper's own script-blind CER in `summary.json` (Table VIII) agrees: on full SiWild, ours with the word model scores 7.9 and janiduchamika with the word model 8.6, so a 6.8-point lead becomes 0.7 points once spelling is neutralised.
- **Corroboration by scoring seats.** No scoring seat raised the mechanism. R2 W6 independently calls the "CTC or sub-500M" category "defined to fit the result" (Minor). That is a related but different basis.
  - Four seats credit the script-blind analysis, but only as applied to SVAB: R1 S5, R2 S4, R3 S1 and EIC S3.
  - R1's summary treats "the best CTC or sub-500M system on SiWild" as surviving. R1 did not examine the English/no-English split, so this is not counter-evidence to the DA's computation.
- **Journal-Fit Reviewer's assessment.** The EIC card does not address C1; its D6 block rests on the babble claim (W1). The validity assessment is therefore the synthesizer's, made on the evidence above:
  - As a measurement statement under the stated reference convention, "lowest SiWild CER among the CTC models" is true.
  - As a claim about accuracy "on real noisy speech", which readers will take to mean hearing, it is not supported once the convention is controlled. The paper's own §VI-E reasoning says so.
  - The defect is repairable, as the DA itself marks it (`block_class: repairable`).
- **Required author response.**
  - Re-scope the claim in the Abstract, §I, §VII(ii) and §VIII.
  - Report SiWild CER split into clips with and without English, next to the script-blind CER, for the CTC baselines and ours.
  - Alternatively, give evidence of an acoustic advantage that survives the convention control.
  - Acknowledge C1 explicitly in the response letter.

### Consensus Analysis

There are 47 sub-claims, decomposed in the Step 1b inventory below. The counts use the four scoring seats (EIC, R1, R2, R3) as the denominator; DA rows are corroboration only and are not counted.

#### Points of Agreement (Consensus)

There is no CONSENSUS-4 sub-claim.

- **[CONSENSUS-3] SC-3:** the babble/robustness claim generalises from one read-speech (bank) speaker. EIC W2, R1 W5 and R3 W8 agree; R2 is silent.
- **[CONSENSUS-3] SC-8:** the English-token count is 118 in §III but 116 in the EN-recall captions, and the paper does not explain why. EIC W7, R1 W7 and R3 (Minor Issues) agree; R2 is silent. R1 traces the difference to an unstated rule that EN recall counts only Latin words of two or more letters.

#### Below the Consensus Bar (#1100)

Few seats does not mean low importance. Each finding is judged on its named criterion and anchored evidence.

- [SINGLE-REVIEWER] EIC: SC-1, the babble "best other system" covers only the public systems run under noise. DA-corroborated (M1a): the DA reports the same sub-claim. The DA is not an independent seat and does not change the count. Severity: EIC Major, DA Major. Count note: EIC says four public systems were run under noise, while DA says three; `results_curve.json` shows the base model was also run, so EIC's count includes it. The substance is the same.
- [SINGLE-REVIEWER] EIC: SC-4 (body claims checkable only in appendix tables), SC-5 (supplement duplicates Appendix A under clashing numbers), SC-6 (near-empty page 7), SC-7 (Table II column labels undefined), SC-9 (bank gap given as 1.0 in the text but 1.1 in Table I), SC-10 (Conclusion drops the clean-read-speech result), SC-11 (the most contamination-proof part of SiWild cannot be redistributed), SC-12 (abbreviation load), SC-13 (stretched line on p. 2).
- [SINGLE-REVIEWER] R1: SC-14 (blanket p < 0.001 / Bonferroni statement contradicted by released p-values; the DA mentions it in prose only, not in a table row), SC-15 (video-level inference rests on 7 unequal clusters), SC-17 (§IV word-model filter contradicted by Table XIII), SC-19 (int8 "without measurable loss" is stated as non-significance, not equivalence), SC-20 (SA-B clean count of 7,810 cannot be reconstructed), SC-22 (single runs behind stage 1 and the ablation arms).
- [SINGLE-REVIEWER] R1: SC-16, the stage-2 ablation does not isolate conversational data. DA-corroborated (M2). Severity: R1 Major, DA Major.
- [SINGLE-REVIEWER] R1: SC-18, the babble claim has no paired test and holds only at 0 dB. DA-corroborated (M1c). Severity: R1 Minor, DA Major.
- [SINGLE-REVIEWER] R1: SC-21, a single annotator with no agreement figure. DA-corroborated (M3, which argues the pass-1/pass-2 test cannot detect shared anchoring). Severity: R1 Minor, DA Major.
- [SINGLE-REVIEWER] R1: SC-23, "halves" is stated without its interval. DA-corroborated (M4, on a different basis: on English-free clips the reduction is 32%). Severity: R1 Minor, DA Major.
- [SINGLE-REVIEWER] R2: SC-24 (script-blind CER not positioned against code-switching metric literature), SC-25 (IndicVoices and robustness benchmarks omitted), SC-26 (Whisper baselines denied the n-gram LM), SC-27 (relayed review claim conflicts with corpus [21]), SC-28 (Distil-Whisper cited for encoder layer distillation), SC-29 ("CTC or sub-500M" category fitted to the result), SC-30 (terminology: "word model", "memorisation"), SC-31 (Whisper CPU-speed claim limited to the runtimes tested), SC-32 (10.4 tokens/word appears to be the author's own measurement), SC-33 to SC-35 (FLEURS wording, citation entries, Qwen3 parameter footnote).
- [SINGLE-REVIEWER] R3: SC-36 (SiWild speakers not described), SC-37 (diglossia/register not addressed), SC-38 (no rule for what counts as an English word), SC-40 (consent, identifiability and removal not addressed), SC-41 (code-switched clips concentrated in one source), SC-42 (speech over music largely excluded), SC-43 (training-data creators not considered), SC-44 (script-blind CER is a lower bound), SC-45 (research-only weights not stated beside the deployment results), SC-46 (Sinhala text-layer extraction), SC-47 (give the code-switched share, 34 of 82).
- [SINGLE-REVIEWER] R3: SC-39, the user-practice justification for the Latin-script convention is asserted, not shown. DA-corroborated (M6, same sentence). Severity: R3 Minor, DA Major.

#### Points of Disagreement

**Disagreement 1: SC-2, whether the robustness claim needs a "noise types seen in training" qualifier**

- **Raised by:** EIC W2 and R1 W5. The abstract presents "held-out 0 dB babble" robustness without saying the noise types match stage-2 training, so the comparison is in-distribution for this model only. DA M1(b) reports the same point.
- **R2's view (Detailed Comments, Argument logic):** "The noise-robustness claim is limited correctly to familiar noise types."
- **Disagreement type:** existence.
- **Editor's resolution:** the sub-claim is upheld for the Abstract, §VII(ii) and §VIII. R2 is correct for §VI-C and §VII(i).
- **Rationale (evidence first):**
  - In the manuscript, "familiar" appears only in §VI-C ("robustness to familiar noise") and §VII(i) ("heavy noise of familiar types").
  - The Abstract ("Under held-out 0 dB babble ... robustness comes from the noise mixing"), §VII(ii) ("most robust in heavy held-out babble") and §VIII ("most robust model we tested in heavy babble") carry no qualifier.
  - R2's statement is accurate for the body but does not cover the headline sentences. The fix is a clause, so it is in the roadmap as must_fix at sentence cost (REV-02).

**Disagreement 2: overall recommendation strength (panel level, not a sub-claim)**

- EIC, R1 and R3 signal Major Revision. R2 signals Minor Revision ("no decision-bearing criterion fails").
- **Type:** severity.
- **Resolution:** under the sprint contract, the mechanical decision governs, and the qualitative recommendation matrix cannot override it. F2 fires from two repairable mandatory blocks. R2's Minor signal is recorded. R2's own D2 warn is consistent with the decision and does not drive it.

**Recorded, not counted as disputes:**

- R1's summary statement that the CTC/sub-500M result survives versus DA C1: resolved in the C1 adjudication above.
- R2 W6 (Minor) versus DA C1 (Critical) on the same headline phrase: under #1098, a gap between a scoring seat and the DA is shown, not counted as a dispute.

### Findings Raised Only by the Devil's Advocate (no roadmap item; response invited)

DA rows never create sub-claims. These items have no scoring-seat counterpart. The author is invited, but not obliged, to respond:

- **M5 (Major).** "Noisy" is asserted but never measured. No SNR or noise-level distribution is given for SiWild, and 46 of the 48 rejections were for music. Anchor: `absence: §III and Tables XIII-XIV — expected an estimated SNR or noise-level distribution for the 82 kept SiWild clips; checked §III, §VI-C, Tables XIII and XIV, supplement Tables I-XIV, LIMITATIONS.md`.
- **DA prose minor points.**
  - "Each design choice tested by paired bootstrap" (§I) is not fully true: the output layer, the LibriSpeech dev-set inclusion and the forced-alignment cutting have no ablation row.
  - The training lists checked for SiWild contamination are not named in the manuscript.
  - Alternative path: a Latin transliteration pass over a CTC baseline's English spans.

### Decision Rationale

The panel agrees on what the paper does well. Every seat credits its candour:

- conceding the Whisper fine-tune's SiWild lead (EIC S1, R2 S2);
- per-system, per-set overlap disclosure (EIC S2, R1 S1, R2 S1);
- the script-blind correction of its own code-switching claim (EIC S3, R1 S5, R2 S4, R3 S1);
- script-generated, reproducible tables (R1 S4).

R1 reproduced the key numbers from `summary.json`. No seat found a fatal flaw, and no seat questions SiWild's novelty (R2: "no prior Sinhala resource that meets all three conditions").

The decision is Major Revision because two mandatory dimensions carry repairable blocks and four mandatory dimensions are at warn or worse (F2 and F3). The blocks concern headline claims, not the data:

1. The babble "best other system" omits most public systems (EIC W1). DA M1 adds that only this model trained on these noise types, and R1 W5 that the claim has no paired test and holds only at 0 dB.
2. The SiWild CTC lead is a spelling-convention effect (DA C1, which I verified from the released outputs).

Further Major findings need re-analysis or rewriting, not new data collection:

- R1: the false multiplicity sentence (W1), few-cluster video inference (W2), the stage-2 attribution (W3, also DA M2) and the contradicted word-model filter (W4).
- R3: undocumented speakers (W1), register (W2), the English-word rule (W3) and consent/removal (W5).

Minor Revision would leave mis-scoped headline claims and a methods statement contradicted by the paper's own audit, so it is not appropriate. Reject is also not warranted: every block is marked repairable, and R2 and R1 both state that the core results survive. The likely outcome of revision is a paper whose main contribution is the test set and the contamination-aware comparison, with the recogniser claims narrowed to what the evidence supports.

### Advisory: layout and typography, outside the panel

The user requested a separate production-editor view (`LAYOUT_report.md`). It is not a panel seat and does not enter the dimension verdicts, the failure conditions or the decision. Its overall verdict is "minor fixes": the six-page body is close to camera-ready, and most problems are in the appendix tables and the supplement. Its items are listed as group ADV in the roadmap with its own severity labels.

Where it overlaps a panel item, the panel item governs:

- ADV-4 overlaps SC-6.
- ADV-6 and ADV-25 overlap SC-5.
- ADV-9 overlaps SC-7.
- ADV-15 overlaps SC-13.
- ADV-20 overlaps SC-8.

---

## Part 2: Revision Roadmap

The `revision-roadmap/1.1` core is reviewer-owned and immutable. Rows are in deterministic source order: seat EIC, R1, R2, R3, DA, then the finding's position in the card, then the sub-claim ordinal. Severity, obligation and cost never set the order. `R<n>` and `S<n>` are transport references, not ranks.

**Machine artifact not emitted.** The schema requires `base_draft_sha256`, `block_manifest_sha256` and exact `proposed_targets` block IDs from a bound block manifest. No base draft or block manifest was bound to this round (the manuscript was supplied as PDF text layers). Inventing block IDs would be fabrication, so the JSON core is deferred to `academic-paper` revision mode, which can bind a manifest. The table rows below carry every other core field. There are no `author_triage` fields.

**Ordinal note.** For findings, the ordinal is W<n>. For editorial-channel items (Minor Issues and Detailed Comments), the ordinal is the item's position after the card's last W finding.

### Step 1b: Weakness Sub-Claim Inventory (working record)

| SC | Parent weakness | Reviewer | Position | Evidence pointer | Severity | Conf. |
|---|---|---|---|---|---|---|
| SC-1 | EIC W1 babble claim broader than tested systems | EIC | raised | `text: Abstract "Under held-out 0 dB babble its error is 32.1% against 38.0% for the best other system"` | major | 5 |
| SC-1 | (DA M1a) | DA | raised | `text: Abstract "Under held-out 0 dB babble its error is 32.1%" … "against 38.0% for the best other system"` | major | 5 |
| SC-2 | EIC W2 abstract omits trained-on noise types | EIC | raised | `text: §VI-C "so this curve measures robustness to familiar noise"` | minor | 4 |
| SC-2 | R1 W5 babble asymmetric by design | R1 | corroborated | `text: Abstract "Under held-out 0 dB babble its error is 32.1%"` | minor | 4 |
| SC-2 | R2 Detailed Comments, Argument logic | R2 | disputed | R2 card: "The noise-robustness claim is limited correctly to familiar noise types." | n/a (no finding) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-2 | (DA M1b) | DA | raised | as M1 | major | 5 |
| SC-3 | EIC W2 bank-speech scope | EIC | raised | as SC-2 EIC row | minor | 4 |
| SC-3 | R1 W5 "on one speaker" | R1 | corroborated | as SC-2 R1 row | minor | 4 |
| SC-3 | R3 W8 one read-speech speaker | R3 | corroborated | `text: §VIII "real-noise mixing makes it the most robust model we tested in heavy babble"` | minor | 3 |
| SC-4 | EIC W3 appendix-only evidence | EIC | raised | `text: §VI-A "Its lead holds in six of the seven videos (Table XIV in the appendix)"` | minor | 4 |
| SC-5 | EIC W4 supplement duplicates appendix | EIC | raised | `text: Availability "a supplement with the full tables"` | minor | 5 |
| SC-6 | EIC W5 near-empty appendix page | EIC | raised | `text: Appendix A, p. 7 "nothing is typed by hand."` | minor | 5 |
| SC-7 | EIC W6 Table II labels | EIC | raised | `table: Table II — column headers N0, M0, B5, B0` | minor | 5 |
| SC-8 | EIC W7 118 vs 116 | EIC | raised | `text: §III "34 contain English words (118 tokens)"` | minor | 4 |
| SC-8 | R1 W7 count differences (part 1) | R1 | corroborated | `table: Table V caption — "116 WORDS IN SIWILD" against §III "118 tokens"` | minor | 5 |
| SC-8 | R3 Minor Issues bullet 2 | R3 | corroborated | R3 Minor Issues: "§III gives 118 English tokens ... Tables V and VIII give 116" | minor (Minor Issues section) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-9 | EIC W8 bank gap 1.0 vs 1.1 | EIC | raised | `table: Table I — Bank column, Ours + word model 4.3 vs janiduchamika XLS-R + WM 3.2` | minor | 3 |
| SC-10 | EIC W9 conclusion drops a mixed result | EIC | raised | `text: §VIII "while that larger Whisper fine-tune remains more accurate on SiWild"` | minor | 4 |
| SC-11 | EIC W10 contamination-proof part not redistributable | EIC | raised | `text: Availability "clips are given as video ID, times and transcript"` | minor | 4 |
| SC-12 | EIC Minor Issues: abbreviation load | EIC | raised | EIC Minor Issues bullet 1 | minor (Minor Issues section) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-13 | EIC Minor Issues: stretched line p. 2 | EIC | raised | EIC Minor Issues bullet 2 | minor (Minor Issues section) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-14 | R1 W1 Bonferroni statement | R1 | raised | `text: §V Metrics "which survives a Bonferroni correction for our roughly 60 comparisons"` | major | 5 |
| SC-15 | R1 W2 seven unequal clusters | R1 | raised | `dataset: SiWild — 82 clips from 7 videos with Kept counts 17/17/17/15/13/2/1 (Table XIV)` | major | 4 |
| SC-16 | R1 W3 stage-2 ablation | R1 | raised | `text: Abstract "gain on SiWild comes from its conversational data"` | major | 4 |
| SC-16 | (DA M2) | DA | raised | `text: Abstract "gain on SiWild comes from its conversational data"` | major | 4 |
| SC-17 | R1 W4 word-model filter | R1 | raised | `text: §IV Word model "any sentence sharing a five-word run with a known test or validation transcript removed"` | major | 5 |
| SC-18 | R1 W5 no paired test, 0 dB only | R1 | raised | `text: Abstract "Under held-out 0 dB babble its error is 32.1%"` | minor | 4 |
| SC-18 | (DA M1c) | DA | raised | as M1 | major | 5 |
| SC-19 | R1 W6 int8 equivalence | R1 | raised | `text: Abstract "word model it runs on CPU in int8 without measurable loss"` | minor | 5 |
| SC-20 | R1 W7 count differences (part 2) | R1 | raised | as SC-8 R1 row; §V 1,308 vs SA-B clean 7,810 | minor | 5 |
| SC-21 | R1 W8 single annotator | R1 | raised | `text: §III Transcription "the annotator confirmed or corrected it"` | minor | 4 |
| SC-21 | (DA M3) | DA | raised | `text: §VI-F "The detectable drafting bias is thus about a tenth"` | major | 4 |
| SC-22 | R1 W9 single runs | R1 | raised | `text: §VII Limitations "Stage 1 was trained once."` | minor | 4 |
| SC-23 | R1 W10 halves without interval | R1 | raised | `text: Abstract "SiWild it halves the base model"` | minor | 5 |
| SC-23 | (DA M4) | DA | raised | `text: Abstract "halves the base model"` | major | 4 |
| SC-24 | R2 W1 CS-metric literature | R2 | raised | `text: §V Metrics "A script-blind CER maps both texts to a consonant skeleton"` | minor | 4 |
| SC-25 | R2 W2 related-work omissions | R2 | raised | `absence: §II Related Work — expected citation of spontaneous/in-the-wild Indic ASR benchmarks and of general ASR robustness benchmarks; checked §I, §II, §VI-C, §VII and references [1]–[48]` | minor | 4 |
| SC-26 | R2 W3 Whisper LM asymmetry | R2 | raised | `text: §VI-D "so greedy decoding does not handicap the Whisper baselines"` | minor | 4 |
| SC-27 | R2 W4 review claim vs [21] | R2 | raised | `text: §I "A 2026 review [2] found" and §II "small code-switched [21] and voice-agent [22] sets have appeared"` | minor | 5 |
| SC-28 | R2 W5 Distil-Whisper citation | R2 | raised | `text: §II "layer distillation [29] trades accuracy for speed"` | minor | 4 |
| SC-29 | R2 W6 fitted category | R2 | raised | `text: Abstract "is the most accurate CTC or sub-500M model"` | minor | 3 |
| SC-30 | R2 W7 terminology | R2 | raised | `text: §V "SA-B thus measures memorisation for these baselines"` | minor | 4 |
| SC-31 | R2 W8 Whisper runtime | R2 | raised | `text: §VI-G "near or slower than real time (CTranslate2 int8 was slower still)"` | minor | 3 |
| SC-32 | R2 Detailed Comments: 10.4 tokens/word | R2 | raised | R2 Detailed Comments, Factual accuracy | n/a (editorial) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-33 | R2 Minor Issues: FLEURS wording | R2 | raised | R2 Minor Issues, Language | n/a (editorial) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-34 | R2 Minor Issues: citation entries | R2 | raised | R2 Minor Issues, Citation Format | n/a (editorial) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-35 | R2 Minor Issues: Qwen3 782M footnote | R2 | raised | R2 Minor Issues, Figures and Tables | n/a (editorial) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-36 | R3 W1 speakers not described | R3 | raised | `absence: §III Sources and clips / Statistics and licence — expected a speaker count and a speaker description (gender, age band, region/dialect, register) for the 82 kept clips; checked §I, §III, §V Test sets, §VII Limitations, Availability, Table XIII, Table XIV, supplement Tables IV–V` | major | 4 |
| SC-37 | R3 W2 diglossia/register | R3 | raised | `absence: §III Transcription and §IV Word model — expected a statement of how colloquial versus literary Sinhala forms are transcribed, the register mix of SiWild, and the register of the word-model text; checked §I, §III, §IV, §V Metrics, §VI-E, §VII, Table XIII, Table XIV` | major | 4 |
| SC-38 | R3 W3 English-word rule | R3 | raised | `text: §III "English words are written in Latin script, numbers as spoken"` | major | 4 |
| SC-39 | R3 W4 user-practice justification | R3 | raised | `text: §VI-E "Latin-script English is what users type and what search and English tools need"` | minor | 3 |
| SC-39 | (DA M6) | DA | raised | `text: §VI-E "since Latin-script English is what users type and what search"` | major | 3 |
| SC-40 | R3 W5 consent/removal | R3 | raised | `text: Availability "SiWild contains only speech its creators published; we do not identify speakers."` | major | 3 |
| SC-41 | R3 W6 CS concentration | R3 | raised | `table: Table XIV — Jm2v8CZAuqQ row, Latin 17 of the 34 total` | minor | 4 |
| SC-42 | R3 W7 music excluded | R3 | raised | `text: §III "and rejected 48 (46 for music)"` | minor | 4 |
| SC-43 | R3 W9 training-data creators | R3 | raised | `text: Availability "the podcast clips are standard-licence videos we use for training only"` | minor | 3 |
| SC-44 | R3 Detailed Comments: script-blind lower bound | R3 | raised | R3 Assumption Audit | n/a (editorial) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-45 | R3 Detailed Comments: research-only weights | R3 | raised | R3 Practical Impact | n/a (editorial) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-46 | R3 Minor Issues: Sinhala text-layer extraction | R3 | raised | R3 Minor Issues bullet 1 | n/a (editorial) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-47 | R3 Minor Issues: code-switched share | R3 | raised | R3 Minor Issues bullet 3 | n/a (editorial) | 4 [CONFIDENCE-SOURCE: report-level] |

Rows not listed are `not-mentioned` (silence, not opposition). Surface-form parity check: no sub-claim was down-rated or credited for its wording. The one existence dispute (SC-2) was resolved against the manuscript text.

### Required Revisions (Must Fix)

| Transport ref | Item | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Consensus | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | REV-01 | Scope the babble "best other system" claim to the systems run under noise, or run the rest | SC-1 | major | `text: Abstract "Under held-out 0 dB babble its error is 32.1% against 38.0% for the best other system"` | 5 — abstract vs Tables II, VII, §V | EIC (DA M1a corroborating: major, conf 5) | SINGLE-REVIEWER | must_fix | sentence: Abstract, §V Systems, §VII(ii) | claim_scope_unsupported: claim, Abstract babble sentence |
| R2 | REV-02 | Add "noise types seen in training" to the headline robustness sentences | SC-2 | minor | `text: §VI-C "so this curve measures robustness to familiar noise"` | 4 — abstract and §VI-C read side by side | EIC, R1 (R2 disputed; arbitrated upheld; DA M1b corroborating) | SPLIT | must_fix | sentence: Abstract, §VII(ii), §VIII | claim_scope_unsupported: claim, Abstract/§VII(ii)/§VIII robustness |
| R3 | REV-03 | Add the one-bank-speaker scope to the robustness claim | SC-3 | minor | `text: §VI-C "so this curve measures robustness to familiar noise"` (EIC W2); `text: §VIII "real-noise mixing makes it the most robust model we tested in heavy babble"` (R3 W8) | 4 — EIC; R1 4; R3 3 | EIC, R1, R3 | CONSENSUS-3 | must_fix | sentence: Abstract, §VIII | claim_scope_unsupported: claim, §VIII robustness sentence |
| R4 | REV-14 | Replace the blanket p < 0.001 / Bonferroni sentence with a listed comparison family and exact, corrected p-values | SC-14 | major | `text: §V Metrics "which survives a Bonferroni correction for our roughly 60 comparisons"` | 5 — values read from released summary.json | R1 | SINGLE-REVIEWER | must_fix | re_analysis: §V Metrics + supplement comparison table | reporting_requirement_unmet: section, §V Metrics |
| R5 | REV-15 | Use a few-cluster method for SiWild video-level inference and tabulate it | SC-15 | major | `dataset: SiWild — 82 clips from 7 videos with Kept counts 17/17/17/15/13/2/1 (Table XIV)` | 4 — cluster resampling expertise | R1 | SINGLE-REVIEWER | must_fix | re_analysis: §V, §VI-A, Table VI | evidence_gap_remains: claim, video-level SiWild claims |
| R6 | REV-16 | Narrow the stage-2 attribution, or run the missing arms | SC-16 | major | `text: Abstract "gain on SiWild comes from its conversational data"` | 4 — ablation design | R1 (DA M2 corroborating: major, conf 4) | SINGLE-REVIEWER | must_fix | re_analysis: Table III, Abstract, §VII(i) | claim_scope_unsupported: claim, stage-2 attribution |
| R7 | REV-17 | Correct the §IV filter description and report clean CER for Bank/YouTube/Omni/SiWild | SC-17 | major | `text: §IV Word model "any sentence sharing a five-word run with a known test or validation transcript removed"` | 5 — cross-checked against analyze.py, Table XIII | R1 | SINGLE-REVIEWER | must_fix | re_analysis: §IV, §V Contamination, Table XIII | method_reproducibility_unresolved: section, §IV Word model |
| R8 | REV-36 | Describe SiWild's speakers | SC-36 | major | `absence: §III Sources and clips / Statistics and licence — expected a speaker count and a speaker description (gender, age band, region/dialect, register) for the 82 kept clips; checked §I, §III, §V Test sets, §VII Limitations, Availability, Table XIII, Table XIV, supplement Tables IV–V` | 4 — speech-corpus documentation | R3 | SINGLE-REVIEWER | must_fix | section: §III + new speaker table | evidence_gap_remains: dataset, SiWild |
| R9 | REV-37 | State the register and transcription rule for colloquial forms | SC-37 | major | `absence: §III Transcription and §IV Word model — expected a statement of how colloquial versus literary Sinhala forms are transcribed, the register mix of SiWild, and the register of the word-model text; checked §I, §III, §IV, §V Metrics, §VI-E, §VII, Table XIII, Table XIV` | 4 — Sinhala register variation | R3 | SINGLE-REVIEWER | must_fix | section: §III Transcription, §IV, §VII | interpretive_ambiguity_remains: dataset, SiWild references |
| R10 | REV-38 | State the English-word vs loanword decision rule | SC-38 | major | `text: §III "English words are written in Latin script, numbers as spoken"` | 4 — code-switching vs borrowing | R3 | SINGLE-REVIEWER | must_fix | section: §III Transcription + token list | method_reproducibility_unresolved: dataset, SiWild references |
| R11 | REV-40 | Correct the identifiability statement; add a removal route and basis | SC-40 | major | `text: Availability "SiWild contains only speech its creators published; we do not identify speakers."` | 3 — speech-data ethics; legal detail outside competence | R3 | SINGLE-REVIEWER | must_fix | section: Availability, Ethics and AI Use + dataset card | reporting_requirement_unmet: section, Availability, Ethics and AI Use |
| R12 | REV-DA-C1 | Re-scope the SiWild CTC/sub-500M accuracy claim; report the English/no-English split | — | critical | `text: §VII "accurate CTC or sub-500M recogniser on real noisy speech"` | 4 — recomputed from released outputs (synthesizer re-verified) | DA (VALIDATED) | DA-CRITICAL | must_fix | re_analysis: Abstract, §I, §VI-A, §VII(ii), §VIII, Table I/VIII | claim_scope_unsupported: claim, "most accurate CTC or sub-500M" |

#### Required Item Details

**R1: Babble comparison subset**
- **Problem**: The abstract's 38.0% "best other system" is the best of the public systems run under noise (SPEAK-ASR, janiduchamika ± WM, TriLinSL + WM, base). Qwen3-ASR, kasunw, omniASR-CTC-1B, omniASR-LLM-300M and the Whisper-small models were not run, and the text never says which systems were.
- **Source**: EIC W1 ("As written, it implies a comparison the paper did not run"). DA M1(a) corroborates.
- **Requirement**: Qualify the abstract and §VII(ii) ("best of the public systems tested in noise"), and in §V name the subset and why it was chosen, or run the remaining systems through the noise curve.
- **Acceptance criteria**: Abstract, §V and §VII(ii) name or bound the systems compared under noise, and no sentence implies a comparison against unrun systems.

**R2: Training-matched noise types in headline sentences**
- **Problem**: The Abstract, §VII(ii) and §VIII present robustness to "held-out" babble without saying the noise types match stage-2 training. The qualifier appears only in §VI-C and §VII(i).
- **Source**: EIC W2 and R1 W5. R2 disputed this; it was arbitrated and upheld (Disagreement 1). DA M1(b) corroborates.
- **Requirement**: Add a qualifier such as "noise types seen in training" to each headline robustness sentence.
- **Acceptance criteria**: Abstract, §VII(ii) and §VIII each state that the held-out noise is of training-matched types.

**R3: One-speaker scope of the robustness result**
- **Problem**: The robustness result comes from noise mixed into one speaker's read banking utterances. The abstract and conclusion state it generally.
- **Source**: EIC W2, R1 W5 and R3 W8 (CONSENSUS-3).
- **Requirement**: Add "on one read-speech (bank) speaker" or equivalent to the abstract and conclusion sentences.
- **Acceptance criteria**: The Abstract and §VIII robustness sentences state the bank/one-speaker scope.

**R4: Multiplicity statement**
- **Problem**: Bonferroni at α = 0.05 over about 60 tests needs p < 0.00083. The released p-values for abstract claims are 0.0010 (SPEAK-ASR, clip level), 0.0014 (SPEAK-ASR, video level) and 0.0012 (stage 2, video level); the synthesizer confirmed these in `summary.json`. The babble and int8 claims have no test, and the comparison family is never listed.
- **Source**: R1 W1. The DA notes it in prose.
- **Requirement**: List the comparison family (comparison, set, level, Δ, CI, p), report exact p-values with the 1/10,000 floor, apply Holm or Bonferroni, and state which abstract claims survive at which level.
- **Acceptance criteria**: A comparison-family table exists, and every abstract claim maps to a row with its corrected significance stated, with no blanket p < 0.001 sentence remaining.

**R5: Few-cluster inference on SiWild**
- **Problem**: The video bootstrap resamples 7 unequal videos, two with 2 and 1 clips. Percentile cluster bootstraps are anti-conservative here; an exact test over 7 units cannot give a two-sided p below about 0.016.
- **Source**: R1 W2.
- **Requirement**: Add an exact sign-flip or permutation test, a wild cluster bootstrap or a mixed-effects model. Report the effect on the 5 videos with 13 or more clips. Tabulate the video-level results, and state that SiWild supports direction-of-effect claims at the video level.
- **Acceptance criteria**: The video-level results appear in a table with a few-cluster-appropriate method, and the text does not claim video-level p < 0.001.

**R6: Stage-2 attribution**
- **Problem**: The "stage-2 data only" arm is a sequential decomposition that also changes the OpenSLR replay, the number of updates and the schedule, the agreement filtering, and adds 3.4 h of SPEAK-ASR-distilled labels (SPEAK-ASR also drafted the SiWild references).
- **Source**: R1 W3. DA M2 corroborates (gains of the same size on bank and SVAB).
- **Requirement**: Reword to "stage 2's data and continued training, not the noise module", or run the missing arms. Report the stage-2 gain against pass-1 and pass-2 references, and ours-vs-SPEAK-ASR-hypothesis CER for stage 1 and stage 2.
- **Acceptance criteria**: The Abstract and §VII(i) attribute the gain only to what the arms isolate, and the distillation check is reported or listed as a limitation.

**R7: Word-model contamination filter**
- **Problem**: §IV says every sentence sharing a five-word run with a test transcript was removed. Table XIII and §V report overlaps with SA-B (1,308 clips), Bank (16), YouTube (23), Omni (38) and SiWild (8).
- **Source**: R1 W4.
- **Requirement**: Describe the filter actually applied, and report clean CER for Bank, YouTube, Omni and SiWild, or rebuild the word model with the stated filter.
- **Acceptance criteria**: The §IV description agrees with Table XIII, and word-model gains are reported on overlap-free subsets for every set with overlap.

**R8: Speaker description**
- **Problem**: There is no speaker count or description (gender, age band, region, register). Clip counts per video are very uneven.
- **Source**: R3 W1.
- **Requirement**: Add a speaker table (or a data statement), report CER by speaker or register group where possible, and soften "real" where the sample cannot support it.
- **Acceptance criteria**: The manuscript or dataset card reports the number of distinct speakers and available speaker attributes per clip.

**R9: Register and colloquial transcription**
- **Problem**: The paper does not say whether colloquial forms are transcribed as spoken or normalised, what register mix SiWild has, or that the word-model text is largely literary.
- **Source**: R3 W2.
- **Requirement**: State the transcription rule with examples, label each clip's register, report CER by register, and add a sentence on the word model's literary bias.
- **Acceptance criteria**: §III states the colloquial-form rule, and the register mix of SiWild is reported.

**R10: English-word decision rule**
- **Problem**: There is no stated rule separating English switches from nativised loans. This choice drives CER and the EN-recall denominator.
- **Source**: R3 W3.
- **Requirement**: State the rule, release the English-token list with each decision, and report EN recall with and without borderline items.
- **Acceptance criteria**: The decision rule is stated in §III, and the token list with decisions is released.

**R11: Identifiability, consent and removal**
- **Problem**: "We do not identify speakers" is inaccurate when video IDs and channel names are listed, one of them a personal name. There is no removal route, and bystanders are not addressed.
- **Source**: R3 W5.
- **Requirement**: Replace the statement, check the kept clips for bystander speech, add a removal-on-request contact and procedure, and state the basis for release briefly.
- **Acceptance criteria**: The Availability section and the dataset card state identifiability accurately and give a removal procedure.

**R12: SiWild CTC/sub-500M accuracy claim (DA C1)**
- **Problem**: On the 48 English-free SiWild clips, ours with the word model and janiduchamika with the word model are level (9.0 vs 8.9, p = 0.93). The 6.8-point lead comes from the 34 English clips under the Latin-script convention, and script-blind CER shows 7.9 vs 8.6.
- **Source**: DA C1, VALIDATED and re-verified from the released outputs. R2 W6 is related.
- **Requirement**: Re-scope the claim in the Abstract, §I, §VII(ii) and §VIII. Report SiWild CER split by English presence, next to script-blind CER, or provide evidence of an acoustic advantage that survives the convention control. Acknowledge C1 in the response letter.
- **Acceptance criteria**: No headline sentence presents the SiWild CTC lead as acoustic accuracy, and the English/no-English and script-blind SiWild results are reported.

### Suggested Revisions (Should Fix / Consider)

| Transport ref | Item | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Consensus | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | REV-04 | Bring per-video clip counts into "six of seven"; move the script-blind result into the body; check appendix policy | SC-4 | minor | `text: §VI-A "Its lead holds in six of the seven videos (Table XIV in the appendix)"` | 4 | EIC | SINGLE-REVIEWER | should_fix | sentence: §VI-A, §VI-E | reader_traceability_reduced: section, §VI-A |
| S2 | REV-05 | Keep one location for full tables; number the supplement S1–S10 | SC-5 | minor | `text: Availability "a supplement with the full tables"` | 5 | EIC | SINGLE-REVIEWER | should_fix | other (surface_id: supplement): supplement numbering and body pointers | reader_traceability_reduced: manuscript, supplement |
| S3 | REV-06 | Fill or remove the near-empty p. 7 | SC-6 | minor | `text: Appendix A, p. 7 "nothing is typed by hand."` | 5 | EIC | SINGLE-REVIEWER | consider | other (surface_id: layout): Appendix A p. 7 | editorial_conformance_unmet: section, Appendix A |
| S4 | REV-07 | Define N/M/B and SNR digits in the Table II caption | SC-7 | minor | `table: Table II — column headers N0, M0, B5, B0` | 5 | EIC | SINGLE-REVIEWER | should_fix | sentence: Table II caption | reader_traceability_reduced: table, Table II |
| S5 | REV-08 | Reconcile 118 vs 116 English tokens; define the EN-recall token rule | SC-8 | minor | `text: §III "34 contain English words (118 tokens)"` | 4 (EIC); R1 5; R3 4 report-level | EIC, R1, R3 | CONSENSUS-3 | should_fix | sentence: §III, §V Metrics | method_reproducibility_unresolved: table, Table V caption |
| S6 | REV-09 | Quote the bank gap consistently (1.0 vs 1.1) | SC-9 | minor | `table: Table I — Bank column, Ours + word model 4.3 vs janiduchamika XLS-R + WM 3.2` | 3 | EIC | SINGLE-REVIEWER | consider | sentence: §VI-A | reader_traceability_reduced: table, Table I |
| S7 | REV-10 | Add the clean-read-speech result to the Conclusion | SC-10 | minor | `text: §VIII "while that larger Whisper fine-tune remains more accurate on SiWild"` | 4 | EIC | SINGLE-REVIEWER | should_fix | sentence: §VIII | claim_scope_unsupported: section, §VIII |
| S8 | REV-11 | State the redistribution trade-off; consider reporting scores on the 65 redistributable clips | SC-11 | minor | `text: Availability "clips are given as video ID, times and transcript"` | 4 | EIC | SINGLE-REVIEWER | should_fix | sentence: §VII Limitations | reporting_requirement_unmet: dataset, SiWild |
| S9 | REV-12 | Add a one-line abbreviation key in §V | SC-12 | n/a (editorial) | n/a (editorial) | n/a | EIC (Minor Issues) | SINGLE-REVIEWER | consider | sentence: §V | reader_traceability_reduced: section, §V |
| S10 | REV-13 | Fix the stretched line in the "Systems." paragraph | SC-13 | n/a (editorial) | n/a (editorial) | n/a | EIC (Minor Issues) | SINGLE-REVIEWER | consider | other (surface_id: layout): p. 2 Systems paragraph | editorial_conformance_unmet: section, §V Systems |
| S11 | REV-18 | Add the paired babble test; scope it to 0 dB | SC-18 | minor | `text: Abstract "Under held-out 0 dB babble its error is 32.1%"` | 4 — bootstrap recomputed by R1 (not re-run by synthesizer) | R1 (DA M1c corroborating: major, conf 5) | SINGLE-REVIEWER | should_fix | re_analysis: Table VI, Abstract | evidence_gap_remains: claim, 0 dB babble |
| S12 | REV-19 | Restate int8 "without measurable loss" as equivalence with a margin; keep the greedy SVAB loss visible | SC-19 | minor | `text: Abstract "word model it runs on CPU in int8 without measurable loss"` | 5 | R1 | SINGLE-REVIEWER | should_fix | sentence: Abstract, §VI-G | claim_scope_unsupported: claim, int8 equivalence |
| S13 | REV-20 | State that SA-B clean excludes 1,482 clips (five-word run or verbatim) | SC-20 | minor | `table: Table V caption — "116 WORDS IN SIWILD" against §III "118 tokens"` (R1 W7 anchor; part 2 concerns §V counts) | 5 | R1 | SINGLE-REVIEWER | should_fix | sentence: §V Contamination | method_reproducibility_unresolved: section, §V |
| S14 | REV-21 | Double-annotate 20–30 clips from scratch; report inter-annotator CER | SC-21 | minor | `text: §III Transcription "the annotator confirmed or corrected it"` | 4 | R1 (DA M3 corroborating: major, conf 4) | SINGLE-REVIEWER | should_fix | new_data: second-annotator subset | evidence_gap_remains: dataset, SiWild references |
| S15 | REV-22 | Repeat the no-noise-module arm with more seeds, or call sub-point differences within run variation | SC-22 | minor | `text: §VII Limitations "Stage 1 was trained once."` | 4 | R1 | SINGLE-REVIEWER | should_fix | re_analysis: Table III | evidence_gap_remains: table, Table III |
| S16 | REV-23 | Give "halves" its interval | SC-23 | minor | `text: Abstract "SiWild it halves the base model"` | 5 | R1 (DA M4 corroborating: major, conf 4) | SINGLE-REVIEWER | should_fix | sentence: Abstract, §VIII | claim_scope_unsupported: claim, "halves" |
| S17 | REV-24 | Position script-blind CER against the code-switching metric literature | SC-24 | minor | `text: §V Metrics "A script-blind CER maps both texts to a consonant skeleton"` | 4 | R2 | SINGLE-REVIEWER | should_fix | sentence: §V Metrics, §II | interpretive_ambiguity_remains: section, §V Metrics |
| S18 | REV-25 | Cite spontaneous Indic and robustness benchmarks in §II | SC-25 | minor | `absence: §II Related Work — expected citation of spontaneous/in-the-wild Indic ASR benchmarks and of general ASR robustness benchmarks; checked §I, §II, §VI-C, §VII and references [1]–[48]` | 4 | R2 | SINGLE-REVIEWER | should_fix | sentence: §II | reader_traceability_reduced: section, §II |
| S19 | REV-26 | State the Whisper LM asymmetry; qualify the bank comparison or run LM fusion | SC-26 | minor | `text: §VI-D "so greedy decoding does not handicap the Whisper baselines"` | 4 | R2 | SINGLE-REVIEWER | should_fix | sentence: §VI-D, §VII | claim_scope_unsupported: claim, bank-set comparison |
| S20 | REV-27 | Qualify the relayed review claim; describe [21] | SC-27 | minor | `text: §I "A 2026 review [2] found" and §II "small code-switched [21] and voice-agent [22] sets have appeared"` | 5 | R2 | SINGLE-REVIEWER | should_fix | sentence: §I, §II | interpretive_ambiguity_remains: section, §I |
| S21 | REV-28 | Cite encoder layer distillation (e.g., DistilHuBERT) for the 12-layer variant | SC-28 | minor | `text: §II "layer distillation [29] trades accuracy for speed"` | 4 | R2 | SINGLE-REVIEWER | should_fix | sentence: §II, §IV | method_reproducibility_unresolved: section, §IV |
| S22 | REV-29 | Replace the "CTC or sub-500M" category with a criterion the evidence supports | SC-29 | minor | `text: Abstract "is the most accurate CTC or sub-500M model"` | 3 | R2 | SINGLE-REVIEWER | should_fix | sentence: Abstract, §I, §VII | claim_scope_unsupported: claim, category definition |
| S23 | REV-30 | Use "n-gram LM" and "training overlap" terminology | SC-30 | minor | `text: §V "SA-B thus measures memorisation for these baselines"` | 4 | R2 | SINGLE-REVIEWER | should_fix | sentence: throughout | interpretive_ambiguity_remains: manuscript, terminology |
| S24 | REV-31 | Limit the Whisper laptop-speed claim to the runtimes tested, or add an MLX/whisper.cpp run | SC-31 | minor | `text: §VI-G "near or slower than real time (CTranslate2 int8 was slower still)"` | 3 | R2 | SINGLE-REVIEWER | should_fix | sentence: §VI-G | claim_scope_unsupported: claim, Whisper CPU speed |
| S25 | REV-32 | State that 10.4 tokens/word is your own measurement and how words were counted | SC-32 | n/a (editorial) | n/a (editorial) | n/a | R2 (Detailed Comments) | SINGLE-REVIEWER | should_fix | sentence: §VI-G | reader_traceability_reduced: claim, 10.4 tokens/word |
| S26 | REV-33 | Fix the FLEURS "no public Sinhala split" wording | SC-33 | n/a (editorial) | n/a (editorial) | n/a | R2 (Minor Issues) | SINGLE-REVIEWER | consider | sentence: §I | interpretive_ambiguity_remains: section, §I |
| S27 | REV-34 | Fix the author fields of [13] and [29]; split [41] into separate entries | SC-34 | n/a (editorial) | n/a (editorial) | n/a | R2 (Minor Issues) | SINGLE-REVIEWER | consider | other (surface_id: references): [13], [29], [41] | editorial_conformance_unmet: section, References |
| S28 | REV-35 | Footnote Qwen3-ASR-0.6B's 782M count | SC-35 | n/a (editorial) | n/a (editorial) | n/a | R2 (Minor Issues) | SINGLE-REVIEWER | consider | sentence: Table I | reader_traceability_reduced: table, Table I |
| S29 | REV-39 | Support or soften the "what users type" justification; name excluded user groups | SC-39 | minor | `text: §VI-E "Latin-script English is what users type and what search and English tools need"` | 3 | R3 (DA M6 corroborating: major, conf 3) | SINGLE-REVIEWER | should_fix | sentence: §VI-E | claim_scope_unsupported: claim, convention justification |
| S30 | REV-41 | Report SiWild EN recall without the career-talk video; note the concentration | SC-41 | minor | `table: Table XIV — Jm2v8CZAuqQ row, Latin 17 of the 34 total` | 4 | R3 | SINGLE-REVIEWER | should_fix | re_analysis: Table V, §VII | evidence_gap_remains: dataset, SiWild code-switching |
| S31 | REV-42 | Note the music-rejection selection effect in §VII | SC-42 | minor | `text: §III "and rejected 48 (46 for music)"` | 4 | R3 | SINGLE-REVIEWER | should_fix | sentence: §VII | claim_scope_unsupported: section, §I motivation |
| S32 | REV-43 | Add one to two sentences on training-data creators (basis, opt-out, benefit) | SC-43 | minor | `text: Availability "the podcast clips are standard-licence videos we use for training only"` | 3 | R3 | SINGLE-REVIEWER | should_fix | sentence: Availability | reporting_requirement_unmet: section, Availability |
| S33 | REV-44 | Say that script-blind CER is a lower bound on hearing errors | SC-44 | n/a (editorial) | n/a (editorial) | n/a | R3 (Detailed Comments) | SINGLE-REVIEWER | consider | sentence: §V Metrics | interpretive_ambiguity_remains: section, §V Metrics |
| S34 | REV-45 | State the research-only licence where deployment results are presented | SC-45 | n/a (editorial) | n/a (editorial) | n/a | R3 (Detailed Comments) | SINGLE-REVIEWER | should_fix | sentence: §VI-G | claim_scope_unsupported: section, §VI-G |
| S35 | REV-46 | Embed a Sinhala font with a proper ToUnicode map | SC-46 | n/a (editorial) | n/a (editorial) | n/a | R3 (Minor Issues) | SINGLE-REVIEWER | consider | other (surface_id: pdf_build): font embedding | editorial_conformance_unmet: manuscript, PDF text layer |
| S36 | REV-47 | Give the code-switched share (34 of 82) in the abstract | SC-47 | n/a (editorial) | n/a (editorial) | n/a | R3 (Minor Issues) | SINGLE-REVIEWER | consider | sentence: Abstract | reader_traceability_reduced: section, Abstract |

Obligation counts: must_fix 12, should_fix 26, consider 10, for 48 items in total.

### Advisory group: layout and typography (outside the panel; not part of the roadmap core)

Source: `LAYOUT_report.md`. These items use the advisory reviewer's own severity labels, and they carry no panel obligation class.

- ADV-1: must-fix. Table VIII is scaled to about 15 pt; set it at its natural width, or drop it.
- ADV-2: must-fix. Supplement Table IX (Lambda) overflows the right margin by 6.6 pt.
- ADV-3: should-fix. The ±s.d. values in Table VII are 5 pt; raise them to at least 6 pt.
- ADV-4: should-fix. Page 7 holds only the appendix heading (see SC-6).
- ADV-5: should-fix. `transcribe.py` renders as TRANSCRIBE.PY in the Table X caption.
- ADV-6: should-fix. Supplement tables are renumbered I–X; use S1–S10 (see SC-5).
- ADV-7: should-fix. Intervals use ASCII hyphens instead of U+2212 (Table VI).
- ADV-8: should-fix. The Table V "best per column in bold" wording does not match what is bolded.
- ADV-9: should-fix. Table II column heads are undefined (see SC-7).
- ADV-10: should-fix. References [21], [30], [31], [41], [42] have wide inter-word gaps; set the bibliography ragged-right and use xurl.
- ADV-11: should-fix. The Availability URL breaks after "https:".
- ADV-12: should-fix. Table XIII has stretched justified cells and "7473 of 9292" without thousands separators.
- ADV-13: nit. Tables II and III stack on p. 4 left.
- ADV-14: should-fix. Table I and Table XI captions are long and in small caps; move definitions to table notes.
- ADV-15: nit. Stretched "Systems." line on p. 2 (see SC-13).
- ADV-16: nit. Model names break at internal hyphens (XLS-/R, OpenSLR-/52).
- ADV-17: nit. "12 − 24 layers" can be misread.
- ADV-18: nit. LM vs WM naming in Tables XIII and XIV; "Min." and "SPEAK" undefined.
- ADV-19: nit. Set names are inconsistent between Table IX and Table I.
- ADV-20: nit (check). 116 vs 118 (see SC-8).
- ADV-21: nit. "[Online]. Available:" appears only in [5]; protect {LibriSpeech}.
- ADV-22: nit. "MacBook" is italic on p. 1 and upright on p. 3.
- ADV-23: nit. Sinhala scale; optional 0.95–1.0.
- ADV-24: nit. Table XIV floats alone on p. 12; the supplement title page is mostly empty.
- ADV-25: should-fix (production). Body points to "the supplement" although the appendix holds the same tables (see SC-5).

### Source-Traceability Checklist

Source order, not a work order. Author triage is collected later in the separate sidecar.

- [ ] R1 — obligation `must_fix`: scope the babble "best other system" claim (REV-01)
- [ ] R2 — obligation `must_fix`: training-matched noise qualifier in headline sentences (REV-02)
- [ ] R3 — obligation `must_fix`: one-bank-speaker scope (REV-03)
- [ ] S1 — obligation `should_fix`: appendix-only evidence (REV-04)
- [ ] S2 — obligation `should_fix`: single table location and S-numbering (REV-05)
- [ ] S3 — obligation `consider`: page 7 (REV-06)
- [ ] S4 — obligation `should_fix`: Table II labels (REV-07)
- [ ] S5 — obligation `should_fix`: 118 vs 116 (REV-08)
- [ ] S6 — obligation `consider`: bank gap rounding (REV-09)
- [ ] S7 — obligation `should_fix`: Conclusion clean-speech clause (REV-10)
- [ ] S8 — obligation `should_fix`: redistribution trade-off (REV-11)
- [ ] S9 — obligation `consider`: abbreviation key (REV-12)
- [ ] S10 — obligation `consider`: stretched line (REV-13)
- [ ] R4 — obligation `must_fix`: comparison family and corrected p-values (REV-14)
- [ ] R5 — obligation `must_fix`: few-cluster inference (REV-15)
- [ ] R6 — obligation `must_fix`: stage-2 attribution (REV-16)
- [ ] R7 — obligation `must_fix`: word-model filter (REV-17)
- [ ] S11 — obligation `should_fix`: paired babble test (REV-18)
- [ ] S12 — obligation `should_fix`: int8 equivalence (REV-19)
- [ ] S13 — obligation `should_fix`: SA-B clean count (REV-20)
- [ ] S14 — obligation `should_fix`: second annotator subset (REV-21)
- [ ] S15 — obligation `should_fix`: single-run ablation arms (REV-22)
- [ ] S16 — obligation `should_fix`: "halves" interval (REV-23)
- [ ] S17 — obligation `should_fix`: CS-metric literature (REV-24)
- [ ] S18 — obligation `should_fix`: related-work benchmarks (REV-25)
- [ ] S19 — obligation `should_fix`: Whisper LM asymmetry (REV-26)
- [ ] S20 — obligation `should_fix`: relayed review claim vs [21] (REV-27)
- [ ] S21 — obligation `should_fix`: distillation citation (REV-28)
- [ ] S22 — obligation `should_fix`: CTC/sub-500M category (REV-29)
- [ ] S23 — obligation `should_fix`: terminology (REV-30)
- [ ] S24 — obligation `should_fix`: Whisper runtime scope (REV-31)
- [ ] S25 — obligation `should_fix`: 10.4 tokens/word source (REV-32)
- [ ] S26 — obligation `consider`: FLEURS wording (REV-33)
- [ ] S27 — obligation `consider`: citation entries (REV-34)
- [ ] S28 — obligation `consider`: Qwen3 parameter footnote (REV-35)
- [ ] R8 — obligation `must_fix`: speaker description (REV-36)
- [ ] R9 — obligation `must_fix`: register and colloquial transcription (REV-37)
- [ ] R10 — obligation `must_fix`: English-word rule (REV-38)
- [ ] S29 — obligation `should_fix`: user-practice justification (REV-39)
- [ ] R11 — obligation `must_fix`: identifiability, consent, removal (REV-40)
- [ ] S30 — obligation `should_fix`: code-switching concentration (REV-41)
- [ ] S31 — obligation `should_fix`: music selection effect (REV-42)
- [ ] S32 — obligation `should_fix`: training-data creators (REV-43)
- [ ] S33 — obligation `consider`: script-blind lower bound (REV-44)
- [ ] S34 — obligation `should_fix`: research-only licence at deployment results (REV-45)
- [ ] S35 — obligation `consider`: Sinhala ToUnicode (REV-46)
- [ ] S36 — obligation `consider`: code-switched share in abstract (REV-47)
- [ ] R12 — obligation `must_fix`: DA C1 re-scope and English/no-English split (REV-DA-C1)

### Journal-Supplied Deadline

- **Exact deadline from source letter**: NOT PROVIDED. No deadline, duration or work estimate is inferred.

### Response Letter Instructions

Please respond to every item using `templates/revision_response_template.md`. The response must include:

- a response for each Required Revision (R1–R12), including the explicit acknowledgement of DA C1;
- a response for each Suggested Revision (adopted, or the reason for not adopting it);
- tracked or marked changes in the manuscript;
- a cross-reference table of new locations.

A response to DA M5 and to the advisory layout items is invited but not required.

### Closing

We encourage you to consider the reviewers' comments carefully and to submit a substantially revised manuscript. The revised manuscript will undergo another round of review.

---

## Part 3: Reviewer Report Summary (Appendix)

| Reviewer | Role | Recommendation | Confidence |
|---|---|---|---|
| Journal-Fit Reviewer (EIC) | Senior speech-and-language-technology researcher, editorial/area-chair experience | Major Revision | 4 |
| Reviewer 1 | ASR evaluation methodologist (statistics) | Major Revision | 4 |
| Reviewer 2 | Low-resource / Indic ASR researcher | Minor Revision | 4 |
| Reviewer 3 | Sociolinguist (Sinhala–English code-switching, speech-data ethics) | Major Revision | 4 |
| Devil's Advocate | Fixed adversarial seat | N/A — findings only | per-finding only |

Confidence is a self-reported scope disclosure only. It is not a weight.

- **Journal-Fit Reviewer**: D5 warn, D6 block (repairable). The paper is in scope, original and unusually candid; the one decision-bearing problem is the abstract's babble comparison (W1), and the appendix and supplement duplicate each other.
- **Reviewer 1 (Methodology)**: D1 warn, D3 warn. The evaluation is careful and reproducible. The multiplicity sentence is false for the abstract's claims, video-level inference rests on 7 clusters, the stage-2 attribution is not isolated, and the word-model filter description is contradicted.
- **Reviewer 2 (Domain)**: D2 warn. The domain content and novelty claim are accurate. Literature, metric positioning, LM-asymmetry and terminology problems are secondary and repairable.
- **Reviewer 3 (Perspective)**: D4 warn. The spelling-convention honesty is a contribution. "Real" lacks a speaker and register description, the English/loanword rule is unstated, and consent and removal are unaddressed.
- **Devil's Advocate**: D3 block (repairable). Key challenge (C1, VALIDATED): on English-free SiWild clips the recogniser is level with an older XLS-R model, so the CTC/sub-500M lead is a convention effect.

## Attachment notes

- The suggested-reference, reviewer-claim and acronym check attachments were appended below by the dispatching session after the decision was final.
- The cross-model check was not run because `ARS_CROSS_MODEL` is not set.

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Hamed, I. (2022) "Benchmarking Evaluation Metrics for Code-Switching Automatic Speech Recognition" arXiv:2211.16319 | Verified |
| R2 | 2 | Javed, T. (2024) "IndicVoices: Towards building an Inclusive Multilingual Speech Dataset for Indian Languages" arXiv:2403.01926 | Verified |
| R2 | 3 | Shah, M. A. (2025) "Speech Robust Bench: A Robustness Benchmark For Speech Recognition" arXiv:2403.07937 | Verified |
| R2 | 4 | de Zuazo, X. (2025) "Whisper-LM: Improving ASR Models with Language Models for Low-Resource Languages" arXiv:2503.23542 | Verified |
| R2 | 5 | Chang, H.-J. et al. (2022) "DistilHuBERT: Speech Representation Learning by Layer-wise Distillation of Hidden-unit BERT" | Verified |
| R2 | 6 | (2026) "Synthetic-to-Real Code-Switched ASR: A Spontaneous Nepali-English Podcast Benchmark" arXiv:2610.30860 | Verified |
| R3 | 1 | Gair, J. W. (1968) "Sinhalese diglossia" | Verified |
| R3 | 2 | Paolillo, J. C. (2000) "Formalizing formality: An analysis of register variation in Sinhala" | Verified |
| R3 | 3 | Poplack, S. (1980) "Sometimes I'll start a sentence in Spanish y termino en español: Toward a typology of code-switching" | Verified |
| R3 | 4 | Myers-Scotton, C. (1993) "Duelling Languages: Grammatical Structure in Codeswitching" | Verified |
| R3 | 5 | Doğruöz, A. S. et al. (2021) "A Survey of Code-switching: Linguistic and Social Perspectives for Language Technologies" | Verified |
| R3 | 6 | Bender, E. M. et al. (2018) "Data Statements for Natural Language Processing: Toward Mitigating System Bias and Enabling Better Science" doi:10.1162/tacl\_a\_00041 | Verified |
| R3 | 7 | Gebru, T. (2021) "Datasheets for Datasets" doi:10.1145/3458723 arXiv:1803.09010 | Verified |
| R3 | 8 | Koenecke, A. (2020) "Racial disparities in automated speech recognition" doi:10.1073/pnas.1915768117 | Verified |

The check can verify whether a reference identifies a work. DataCite and JaLC metadata can also corroborate the first author's family name. Verify the authors and year against the source and check whether it supports the recommendation.

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 44 of 44 findings from 5 reviewers: it marked 2 as contradicted, and 10 cannot be checked from the manuscript alone.

The judge marked these findings as contradicted by the manuscript. The script checked only the words of each quote: that they occur in the manuscript, or, for words the finding quotes, that they do not. The judge gave the locations, and the script did not check them. Read each quote to decide:
- Devil's Advocate · M1: Overgeneralization (D3)
  > “omniASR-CTC-300M (base) 11.1 29.2 39.6 40.3 79.2 37.8” (Table II (also Table VII))
- Reviewer 2 · W4: Relayed review claim conflicts with the code-switched corpus the paper uses
  > “Code-switched test \[21\] 62 0.14 read, code-switched” (Table XIII)

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.


## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 177: CS (the initials before its parentheses do not spell it)
- Body, line 518: DB (the initials before its parentheses do not spell it)
- Body, line 620: RTF (the initials before its parentheses do not spell it)
- Body, line 786: ICTer (the initials before its parentheses do not spell it)
- Body, line 791: ICON (the initials before its parentheses do not spell it)
- Body, line 819: ICML (the initials before its parentheses do not spell it)
- Body, line 867: ICASSP (the initials before its parentheses do not spell it)
- Body, line 942: MIT (the initials before its parentheses do not spell it)
- Body, line 973: IC2E (the initials before its parentheses do not spell it)
- Body, line 994: WER (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 1 | Not defined | PAGE | 12 |
| Body | 4 | Not defined | CTC | 40 |
| Body | 19 | Not defined | CPU | 36 |
| Body | 42 | Not defined | FLEURS | 4 |
| Body | 59 | Not defined | AWS | 7 |
| Body | 59 | Not defined | GPU | 11 |
| Body | 65 | Not defined | WORK | 1 |
| Body | 66 | Not defined | ASR | 92 |
| Body | 66 | Not defined | DNN | 1 |
| Body | 66 | Not defined | HMM | 2 |
| Body | 67 | Not defined | LF | 2 |
| Body | 68 | Not defined | MMI | 2 |
| Body | 70 | Not defined | XLS | 19 |
| Body | 71 | Not defined | BERT | 12 |
| Body | 71 | Not defined | MMS | 1 |
| Body | 79 | Not defined | SPEAK | 64 |
| Body | 92 | Not defined | SET | 3 |
| Body | 92 | Not defined | SIWILD | 10 |
| Body | 92 | Not defined | TEST | 7 |
| Body | 92 | Not defined | THE | 38 |
| Body | 95 | Not defined | BY | 16 |
| Body | 95 | Not defined | CC | 14 |
| Body | 126 | Not defined | ID | 3 |
| Body | 127 | Not defined | IV | 1 |
| Body | 133 | Not defined | NFC | 1 |
| Body | 144 | Not defined | CER | 31 |
| Body | 151 | Not defined | YODAS2 | 1 |
| Body | 154 | Not defined | MUSAN | 4 |
| Body | 156 | Not defined | SNR | 7 |
| Body | 157 | Not defined | RIR | 1 |
| Body | 162 | Not defined | KenLM | 3 |
| Body | 168 | Not defined | ONNX | 9 |
| Body | 171 | Not defined | SETUP | 1 |
| Body | 175 | Not defined | SVAB | 28 |
| Body | 176 | Not defined | SA | 24 |
| Body | 199 | Not defined | LLM | 4 |
| Body | 200 | Not defined | LoRA | 2 |
| Body | 204 | Not defined | MLX | 4 |
| Body | 217 | Not defined | EN | 5 |
| Body | 224 | Not defined | GB | 18 |
| Body | 224 | Not defined | NVIDIA | 1 |
| Body | 224 | Not defined | RTX | 10 |
| Body | 225 | Not defined | CUDA | 1 |
| Body | 318 | Not defined | TABLE | 15 |
| Body | 319 | Not defined | BEST | 5 |
| Body | 319 | Not defined | BETTER | 4 |
| Body | 319 | Not defined | BOLD | 5 |
| Body | 319 | Not defined | CLIPS | 17 |
| Body | 319 | Not defined | COLUMN | 5 |
| Body | 319 | Not defined | EVERY | 3 |
| Body | 319 | Not defined | HAVE | 2 |
| Body | 319 | Not defined | IN | 24 |
| Body | 319 | Not defined | IS | 13 |
| Body | 319 | Not defined | KNOWN | 3 |
| Body | 319 | Not defined | LEFT | 1 |
| Body | 319 | Not defined | LOWER | 3 |
| Body | 319 | Not defined | NO | 6 |
| Body | 319 | Not defined | ON | 14 |
| Body | 319 | Not defined | OVER | 6 |
| Body | 319 | Not defined | PER | 14 |
| Body | 319 | Not defined | POOLED | 2 |
| Body | 319 | Not defined | RIGHT | 1 |
| Body | 319 | Not defined | SETS | 2 |
| Body | 319 | Not defined | SYSTEM | 8 |
| Body | 319 | Not defined | TO | 10 |
| Body | 320 | Not defined | AND | 14 |
| Body | 320 | Not defined | CARD | 2 |
| Body | 320 | Not defined | FULL | 5 |
| Body | 320 | Not defined | ITS | 7 |
| Body | 320 | Not defined | MARKS | 1 |
| Body | 320 | Not defined | MODEL | 9 |
| Body | 320 | Not defined | OR | 5 |
| Body | 320 | Not defined | PUBLIC | 3 |
| Body | 320 | Not defined | SPLITS | 2 |
| Body | 320 | Not defined | STATED | 1 |
| Body | 320 | Not defined | THAT | 5 |
| Body | 321 | Not defined | BENCH | 4 |
| Body | 321 | Not defined | BUT | 2 |
| Body | 321 | Not defined | CLEAN | 3 |
| Body | 321 | Not defined | DATA | 2 |
| Body | 321 | Not defined | LIKELY | 1 |
| Body | 321 | Not defined | NOT | 4 |
| Body | 321 | Not defined | OF | 14 |
| Body | 321 | Not defined | OTHER | 2 |
| Body | 321 | Not defined | SAME | 2 |
| Body | 321 | Not defined | VIDEOS | 2 |
| Body | 322 | Not defined | AT | 11 |
| Body | 322 | Not defined | AUDIO | 8 |
| Body | 322 | Not defined | CORPUS | 3 |
| Body | 322 | Not defined | FIVE | 4 |
| Body | 322 | Not defined | OMNI | 1 |
| Body | 322 | Not defined | OUR | 7 |
| Body | 322 | Not defined | QWEN3 | 1 |
| Body | 322 | Not defined | RUN | 5 |
| Body | 322 | Not defined | SHARES | 3 |
| Body | 322 | Not defined | SPLIT | 1 |
| Body | 322 | Not defined | WHOSE | 4 |
| Body | 322 | Not defined | WITH | 13 |
| Body | 322 | Not defined | WM | 30 |
| Body | 322 | Not defined | WORD | 12 |
| Body | 323 | Not defined | ARE | 5 |
| Body | 323 | Not defined | AS | 7 |
| Body | 323 | Not defined | BEAM | 2 |
| Body | 323 | Not defined | IT | 5 |
| Body | 323 | Not defined | LIKE | 1 |
| Body | 323 | Not defined | RUNS | 3 |
| Body | 323 | Not defined | SEARCH | 2 |
| Body | 323 | Not defined | WHOLE | 1 |
| Body | 517 | Not defined | HELD | 2 |
| Body | 517 | Not defined | MUSIC | 2 |
| Body | 517 | Not defined | NOISE | 9 |
| Body | 517 | Not defined | OUT | 2 |
| Body | 518 | Not defined | BABBLE | 2 |
| Body | 518 | Not defined | MEAN | 5 |
| Body | 518 | Not defined | SHOWN | 1 |
| Body | 519 | Not defined | ALL | 3 |
| Body | 519 | Not defined | DRAWS | 3 |
| Body | 519 | Not defined | THREE | 2 |
| Body | 561 | Not defined | EACH | 9 |
| Body | 561 | Not defined | EFFECT | 2 |
| Body | 561 | Not defined | PAIRED | 2 |
| Body | 561 | Not defined | POINTS | 2 |
| Body | 562 | Not defined | FIRST | 5 |
| Body | 562 | Not defined | ZERO | 2 |
| Body | 563 | Not defined | ROWS | 1 |
| Body | 563 | Not defined | SEED | 1 |
| Body | 629 | Not defined | MB | 3 |
| Body | 634 | Not defined | FACTOR | 2 |
| Body | 634 | Not defined | LAMBDA | 7 |
| Body | 634 | Not defined | REAL | 2 |
| Body | 634 | Not defined | TIME | 5 |
| Body | 635 | Not defined | ARM | 2 |
| Body | 635 | Not defined | CLIP | 7 |
| Body | 635 | Not defined | COLD | 3 |
| Body | 635 | Not defined | HOUR | 1 |
| Body | 635 | Not defined | INT8 | 3 |
| Body | 635 | Not defined | MEDIAN | 3 |
| Body | 635 | Not defined | ONE | 9 |
| Body | 635 | Not defined | START | 2 |
| Body | 636 | Not defined | FASTER | 2 |
| Body | 637 | Not defined | TABLES | 1 |
| Body | 637 | Not defined | THERE | 2 |
| Body | 736 | Not defined | NC | 2 |
| Body | 753 | Not defined | AI | 2 |
| Body | 753 | Not defined | ETHICS | 1 |
| Body | 753 | Not defined | USE | 1 |
| Body | 781 | Not defined | IEEE | 6 |
| Body | 785 | Not defined | ICT | 1 |
| Body | 808 | Not defined | AAAI | 1 |
| Body | 819 | Not defined | PMLR | 1 |
| Body | 836 | Not defined | MUCS | 1 |
| Body | 841 | Not defined | ASCEND | 1 |
| Body | 843 | Defined again | LREC | 2 |
| Body | 933 | Not defined | YODAS | 1 |
| Body | 976 | Not defined | ACM | 1 |
| Body | 976 | Not defined | SIGMOD | 1 |
| Body | 991 | Not defined | AN | 2 |
| Body | 991 | Not defined | BLIND | 2 |
| Body | 991 | Not defined | BOTH | 1 |
| Body | 991 | Not defined | MAIN | 2 |
| Body | 991 | Not defined | MAPS | 1 |
| Body | 991 | Not defined | SCRIPT | 4 |
| Body | 991 | Not defined | SO | 4 |
| Body | 991 | Not defined | TEXTS | 2 |
| Body | 992 | Not defined | COUNTS | 2 |
| Body | 992 | Not defined | RECALL | 2 |
| Body | 992 | Not defined | SHARE | 2 |
| Body | 992 | Not defined | SPELLS | 1 |
| Body | 992 | Not defined | WORDS | 5 |
| Body | 993 | Not defined | LATIN | 3 |
| Body | 993 | Not defined | PASS | 6 |
| Body | 993 | Not defined | SECOND | 2 |
| Body | 993 | Not defined | VALUE | 1 |
| Body | 1268 | Not defined | BANK | 2 |
| Body | 1268 | Not defined | CODE | 2 |
| Body | 1268 | Not defined | MIXED | 1 |
| Body | 1268 | Not defined | READ | 1 |
| Body | 1268 | Not defined | SPEECH | 2 |
| Body | 1269 | Not defined | FILES | 1 |
| Body | 1269 | Not defined | WAS | 2 |
| Body | 1501 | Not defined | FOR | 4 |
| Body | 1501 | Not defined | SEE | 1 |
| Body | 1501 | Not defined | WHICH | 4 |
| Body | 1506 | Not defined | YT | 1 |
| Body | 1636 | Not defined | IDLE | 1 |
| Body | 1636 | Not defined | MIN | 1 |
| Body | 1636 | Not defined | SPEED | 1 |
| Body | 1637 | Not defined | BUILD | 1 |
| Body | 1637 | Not defined | CHECKS | 1 |
| Body | 1637 | Not defined | PASSES | 3 |
| Body | 1638 | Not defined | AFTER | 6 |
| Body | 1638 | Not defined | APPLE | 1 |
| Body | 1638 | Not defined | CORES | 1 |
| Body | 1638 | Not defined | MODELS | 2 |
| Body | 1638 | Not defined | OURS | 3 |
| Body | 1638 | Not defined | UP | 2 |
| Body | 1638 | Not defined | WARM | 2 |
| Body | 1639 | Not defined | DECODE | 1 |
| Body | 1639 | Not defined | LIMIT | 1 |
| Body | 1639 | Not defined | NEW | 1 |
| Body | 1639 | Not defined | RAISE | 1 |
| Body | 1639 | Not defined | STOPS | 1 |
| Body | 1639 | Not defined | TOKENS | 2 |
| Body | 1734 | Not defined | AP | 1 |
| Body | 1734 | Not defined | BILLED | 1 |
| Body | 1734 | Not defined | IMAGE | 2 |
| Body | 1734 | Not defined | KHZ | 1 |
| Body | 1734 | Not defined | SOUTH | 1 |
| Body | 1734 | Not defined | WAV | 1 |
| Body | 1735 | Not defined | SUMMED | 2 |
| Body | 1736 | Not defined | ALSO | 1 |
| Body | 1736 | Not defined | CORE | 1 |
| Body | 1736 | Not defined | COST | 1 |
| Body | 1736 | Not defined | MEMORY | 1 |
| Body | 1736 | Not defined | PINNED | 2 |
| Body | 1736 | Not defined | PRICE | 1 |
| Body | 1736 | Not defined | QUOTA | 1 |
| Body | 1736 | Not defined | SPIN | 1 |
| Body | 1736 | Not defined | VCPU | 2 |
| Body | 1737 | Not defined | CLIENT | 1 |
| Body | 1737 | Not defined | FROM | 2 |
| Body | 1737 | Not defined | PLUS | 1 |
| Body | 1737 | Not defined | ROUND | 3 |
| Body | 1737 | Not defined | TRIP | 3 |
| Body | 1738 | Not defined | ABOUT | 2 |
| Body | 1738 | Not defined | CHANGE | 1 |
| Body | 1740 | Not defined | LAST | 2 |
| Body | 1740 | Not defined | RAN | 1 |
| Body | 1740 | Not defined | SLOW | 1 |
| Body | 1740 | Not defined | TWICE | 1 |
| Body | 1741 | Not defined | HOST | 1 |
| Body | 1741 | Not defined | KEEP | 1 |
| Body | 1741 | Not defined | SLOWED | 1 |
| Body | 1741 | Not defined | WE | 1 |
| Body | 1742 | Not defined | BURST | 1 |
| Body | 1742 | Not defined | LAYER | 2 |
| Body | 1742 | Not defined | USED | 1 |
| Body | 1744 | Not defined | vCPU | 1 |
| Body | 1977 | Not defined | CUT | 2 |
| Body | 1977 | Not defined | INTO | 1 |
| Body | 1977 | Not defined | LENGTH | 1 |
| Body | 1977 | Not defined | LIVE | 1 |
| Body | 1977 | Not defined | MOST | 1 |
| Body | 1977 | Not defined | WHEN | 1 |
| Body | 1978 | Not defined | ENDS | 1 |
| Body | 1978 | Not defined | PAUSE | 1 |
| Body | 1978 | Not defined | READY | 1 |
| Body | 1978 | Not defined | RETURN | 1 |
| Body | 1978 | Not defined | SOON | 1 |
| Body | 1978 | Not defined | TEXT | 2 |
| Body | 1978 | Not defined | WOULD | 1 |
| Body | 1979 | Not defined | GREEDY | 1 |
| Body | 2005 | Not defined | LM | 4 |
| Body | 2005 | Not defined | NONE | 1 |
| Body | 2005 | Not defined | OCCURS | 1 |
| Body | 2006 | Not defined | ADDS | 1 |
| Body | 2006 | Not defined | CURVE | 1 |
| Body | 2006 | Not defined | EXCEPT | 1 |
| Body | 2006 | Not defined | SNRS | 1 |
| Body | 2006 | Not defined | TYPES | 1 |
| Body | 2034 | Not defined | TTS | 1 |
| Body | 2086 | Not defined | KEPT | 2 |
| Body | 2087 | Not defined | FOUR | 1 |
| Body | 2087 | Not defined | MEDIUM | 1 |
| Body | 2087 | Not defined | VIDEO | 1 |
| Body | 2088 | Not defined | BASE | 1 |
| Body | 2088 | Not defined | STD | 1 |
| Body | 2089 | Not defined | GAVE | 1 |
| Body | 2089 | Not defined | LISTED | 1 |
| Body | 2089 | Not defined | THEY | 1 |
| Body | 2089 | Not defined | TOTALS | 1 |
| Body | 2089 | Not defined | TWO | 1 |
| Body | 2089 | Not defined | USABLE | 1 |
| Body | 2103 | Not defined | TV | 2 |
| Body | 2127 | Not defined | IAM | 1 |
