# Phase 0 — Field Analysis (STT paper, 25 Dec 2026)

Manuscript: sinhala-stt/paper/main.tex (+ abstract, body, results, discussion, conclusion, notes, tables/*.tex), built main.pdf (11 pages: body+refs pp. 1-6, appendix pp. 7-11), supplement.pdf (5 pages), refs.bib (54 entries).

| Dimension | Analysis |
|---|---|
| Primary discipline | Automatic speech recognition for a low-resource language (Sinhala) |
| Secondary | Benchmark/test-set construction and evaluation methodology; on-device and serverless deployment |
| Paradigm | Empirical, quantitative |
| Methodology | New test set (82 clips, one annotator, two passes) + comparison of 11 public systems and ours on 7 test sets + ablation, paired bootstrap, Holm correction + latency/cost benchmarks |
| Target | SCSE 2027 (IEEE, 4-6 pages, double-blind), from the author's earlier instruction; arXiv copy with appendix |
| Maturity | Advanced; 19 internal review rounds recorded in reviews.md |

## Coverage

| Part | Status |
|---|---|
| Abstract | read |
| §I Introduction, §II Related Work, §III SiWild, §IV Recogniser, §V Setup | read (LaTeX source) |
| §VI Results (A-F) | read in part (opening of each paragraph); text-readable, reviewers get the full source |
| §VII Discussion and Limitations, §VIII Conclusion, Availability/Ethics/AI Use | read in part; text-readable |
| Tables I, II, IV | read (rendered PDF pp. 4-5) |
| Tables III (ablation), V (code-switching) | not read in Phase 0; text-readable (tables/*.tex), no copy needed |
| Figures | none (no figure environment, no embedded image) |
| Embedded images | none |
| Appendix A full tables (pp. 7-11), Appendix B Transcript quality (notes.tex) | not read in Phase 0; text-readable, no copy needed |
| supplement.pdf | page 1 read; rest text-readable |
| refs.bib | not read in Phase 0; text-readable |

## Reviewer Configuration Cards

### Card #1 — Journal-Fit Reviewer (EIC)
**Identity**: Senior programme-committee member for SCSE 2027, a speech and language technology researcher who has handled many short IEEE conference papers on South Asian language technology.
**Review focus**:
1. Check whether the title, abstract and contribution bullets claim only what the results show [title; abstract; §I bullets].
2. Check whether the body plus references fit the 6-page limit and whether the arXiv appendix/supplement split works for an SCSE reader [main.pdf pp. 1-6; main.tex \ifappendix].
3. Check submission readiness for a double-blind venue: the current copy carries the author's name, ORCID and repository/Hub links [title block; Availability section].
4. Check whether a reader can tell in one pass what is new (test set vs. recogniser vs. comparison) and why it matters [§I; §VIII].

### Card #2 — Peer Reviewer 1 (Methodology)
**Identity**: Statistician of ASR evaluation, specialising in paired and cluster bootstrap tests, multiple-comparison control and annotation protocols for small test sets.
**Review focus**:
1. Check the paired bootstrap, the video-level resampling and the Holm correction over the stated number of comparisons, and whether the wording follows the adjusted results [§V Metrics; Table VII in appendix].
2. Check the contamination reasoning and the dagger marks per system and set [§V Contamination; Table I caption].
3. Check the transcription protocol: one annotator who also built a compared system, pass-1 drafts from another compared system, and the measured draft bias [§III Transcription; Appendix B].
4. Check the noise-curve design (held-out files of trained noise types, three draws, two clean source sets) and what it can support [§V Test sets; §VI-C; Table II].
5. Check the ablation design (single runs vs. seed repeats) and whether the attributions in §VI-D follow from it [§VI-D; Table III; Table VIII].
6. Check that the numbers in the text come from the generated tables (\R{} keys) and agree with the released outputs [results.tex header; tables/numbers.tex; Availability].

### Card #3 — Peer Reviewer 2 (Domain)
**Identity**: Researcher in low-resource and South Asian ASR, working on self-supervised encoders, CTC decoding with n-gram models and code-switched speech recognition.
**Review focus**:
1. Check whether the related work covers prior Sinhala ASR, Indian-language benchmarks and code-switching benchmarks, and whether each cited work is described correctly [§II].
2. Check whether the baseline set and its configuration are fair: Whisper models greedy without a word model, Qwen3 8-bit MLX, CTC baselines with our word model [§V Systems; §VII Limitations].
3. Check the validity and interpretation of the script-blind CER and EN recall as code-switching measures [§V Metrics; §VI-E; Table V].
4. Check the recogniser recipe (head replacement, two stages, word model, 12-layer distillation) against standard practice and whether design choices are justified [§IV].
5. Check the spelling convention for English words and loanwords in the references and its effect on comparisons [§III Transcription; §VI-E].

### Card #4 — Peer Reviewer 3 (Practical deployment and data ethics)
**Identity**: Speech-product engineer who deploys ASR in call-centre and voice-app settings, with working knowledge of dataset licensing and consent for community-sourced speech.
**Review focus**:
1. Check the CPU, GPU and Lambda latency and cost claims, and whether comparisons are like-for-like (memory, threads, build, cold vs. warm) [§VI-F; Table IV; appendix Tables XI-XIII].
2. Check whether the results answer what a practitioner needs: live segmentation cost, the Whisper 448-token limit, cold starts [§VI-F].
3. Check licensing and ethics statements: research-only weights, standard-licence news clips, podcast clips used for training without opt-in, removal route, children's voices, allegations in news clips [Availability section].
4. Stakeholder scope: check who the manuscript assumes benefits from the test set and recogniser, who bears the cost (creators and speakers whose public videos are used), and which speakers, registers or dialects the test set may not represent [§I; §III; Availability; §VII Limitations].

## Stakeholder Coverage
Seat: Card #4 (Peer Reviewer 3), Review Focus item 4
Check: who is assumed to benefit, who bears the cost, and which speakers or registers are not represented [§I; §III; Availability; §VII]
Competence basis: product deployment for real users plus dataset licensing and consent knowledge.

Fixed fifth seat: Devil's Advocate (no card).

## Review Strategy Recommendations
- The paper has had 19 internal rounds; reviewers should look for remaining overclaims and stale numbers rather than re-raise settled points, and should verify numbers against eval/results/summary.json where they can.
- No blind copy exists yet (author instruction: do not make it until asked).
- Execution provenance: all five seats will run on the same model family (Claude Opus 5.5) in fresh contexts with no access to each other's reports; cross-model review is not active. Same-family errors may be correlated.
