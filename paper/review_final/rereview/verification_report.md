# Verification report (re-review of the revised manuscript)

Inputs checked: `rereview/main.txt`, `rereview/supplement.txt`, `abstract.tex`, `body.tex`, `results.tex`, `discussion.tex`, `conclusion.tex`, `tables/numbers.tex`, `eval/results/summary.json`, `reviews.md` (Round 18), `LIMITATIONS.md`. Layout not judged.

## Verdict

Most required changes are addressed. Items 3, 5 and 7 are only partly addressed, and the revision introduced a few small but real problems (one broken sentence, one abstract number that no table shows, two wordings that claim too much).

## Required items

| # | Status | Revised text that addresses it | Still missing |
|---|---|---|---|
| 1 Babble comparison vs. systems run under noise | Addressed | Abstract: "against 38.0% for the best of four other systems run under noise"; Table II caption: "ONLY THESE SYSTEMS WERE RUN UNDER NOISE"; §VI-C names TriLinSL, janiduchamika, SPEAK-ASR; §VII(ii) "among the systems run under noise" | §V Systems still does not say which systems were run under noise (Table II does). |
| 2 Noise types match training | Addressed | Abstract "from held-out files of a noise type seen in training"; §VII(ii) "of a trained noise type"; §VIII "in heavy babble of a trained noise type"; Table II caption "NOISE TYPES USED IN STAGE-2 TRAINING" | — |
| 3 One read-speech speaker (bank) | Partly | §VI-C "at 0 dB on bank speech"; §V "100 banking utterances by one speaker" | The abstract ("In 0 dB babble … its error is 32.1%"), §VII(ii) and §VIII make the robustness claim without saying it rests on bank speech from one speaker. §VIII also says "better on clean read speech" without "of one speaker", although Round 18 says this was added everywhere. See also new problem N4. |
| 4 CTC lead rests on the English convention | Addressed | Abstract "It leads the other CTC models on clips with English words … but on the 48 clips without English a CTC baseline with our word model is level (8.9 vs. 9.0%)"; §VI-A split with p = 0.927; Table VIII "SiWild CER by clip" next to script-blind CER; §I, §VII(ii) and §VIII all re-scoped; the "sub-500M" claim is gone | Table VIII has no row for omniASR-CTC-1B, the system behind the abstract's "29.9% for the best" (N3). No response letter was found; Round 18 of `reviews.md` is the only acknowledgement. |
| 5 Bonferroni claim, family, exact corrected p | Partly | §V "Over all 200 paired comparisons we report, Holm correction keeps … significant (adjusted p≤0.047) … video-level bootstrap does not survive the correction (adjusted p=0.062)" | The family is not listed, and adjusted p-values are not tabulated anywhere: neither the appendix nor the supplement prints p-values. About 160 of the 200 comparisons (97 public-split comparisons and 63 system-versus-ours comparisons) are not printed at all, so "we report" is not accurate. The stage-2 gain per video, one of the p-values the reviewer cited, has a Holm-adjusted p of 0.054 (`holm:adj:vboot:stage2`), and the paper does not mention it (N5). |
| 6 Inference with few clusters | Addressed | §V "SPEAK-ASR's lead in six of seven videos has a sign-test p of 0.125"; Table XIV gives per-video CER and clip counts | The sign test appears only in the text, not in a table (minor). |
| 7 Stage-2 attribution | Partly | §VI-D "stage 2 without the module (its conversational data, OpenSLR-52 replay and 20,000 more updates) gives −3.2"; §IV "partly distilled from a compared system" | The abstract ("the final stage's gain on SiWild to its training data") and §VII(i) ("helps on SiWild through its training data") still leave out the 20,000 extra updates, which the reviewer named as a confound. |
| 8 Word-model filter description; clean CER | Addressed | §IV "with any sentence sharing a five-word run with our validation or development-test transcripts removed (the public test sets were chosen later; dropping the clips that overlap the corpus changes our CER on any set by at most 0.3 points)"; Table XIII LM column | Clean CER per set is given only as a bound (plus SA-B clean). "Our CER" should read "our CER with the word model": greedy CER on Omni moves 0.4 on the same subset. |
| 9 Speakers | Addressed (gap disclosed) | §III "Speakers were not annotated."; §VII "its speakers were not annotated" | No speaker count or demographics. This is acceptable as an honest disclosure. |
| 10 Colloquial rule; word-model register | Addressed | §III "Colloquial forms and numbers are written as spoken"; §IV "mostly web text" | — |
| 11 English versus loanword rule | Addressed | §III "A word said as English is written in Latin script and a loanword said the Sinhala way (කාර්, 'car') in Sinhala script, decided word by word without a fixed list; the Latin tokens are released." `eval/results/siwild_latin_tokens.tsv` exists (118 rows plus a header). | — |
| 12 Identifiability, basis, removal | Addressed | Availability: "it names each source video and channel, so speakers can be identified from the public videos; we add no speaker labels, and a clip is removed on request through the repository's issue tracker"; "We release the audio of the CC BY clips with attribution" | The legal basis (CC BY permits redistribution) is only implied. `LIMITATIONS.md` says "Consent beyond the public licence is not documented", but the paper does not say so. The dataset card was not checked (remote). |

## Suggested items

- **Done:** 14 (S1–S10), 16, 17 (caption: "only words of two or more Latin letters count"), 19, 23, 24, 29, 30, 32, 33, 34, 35 (partly: "training overlap" is used, "word model" kept), 36, 38, 40 (782 in the Params column), 41, 42, 48. Layout items 15 and 22 were left to the layout reviewer.
- **Partly done:** 13 (the script-blind result is in the body; per-video clip counts are not), 25 (283 and 1,308 are given, but the union of 1,482 is never stated, so 7,810 still cannot be reconstructed), 28 (an interval is given for fine-tuning, not for the "halves" figure), 31 (the limitation is stated; the bank comparison is not qualified), 37 (the figure is now marked as our measurement; how words were counted is not stated).
- **Not done, and Round 18 says so on purpose:** 20 (65 CC BY clips), 26 (second annotator), 39 (the combined Whisper-small reference [43]), the n-gram model for Whisper (31), the speaker table, the SNR estimate.
- **Not done, and not listed in Round 18:**
  - 18: bank gap still "1.0 points" in the text against 4.3 − 3.2 = 1.1 in Table I.
  - 21: no key for the abbreviations.
  - 27: no statement on run-to-run variation for the ablation arms.
  - 43: the music selection effect is not in the limitations.
  - 44: nothing on the podcast creators.
  - 45: the script-blind score is not called a lower bound.
  - 46: the licence is not stated in §VI-G.
  - 47: "මැක්බ˘ක්" still extracts wrongly from the PDF text layer.

## Number checks

97 numbers checked: every number in the abstract; the new numbers in the body (English/no-English split, Holm-adjusted p-values, sign test, babble bootstrap, int8 margin, overlap maximum, 118/116/17 and 33/71/58); the "SiWild CER by clip" columns of Table VIII; and the LM column of Table XIII against `lmclean` n − n_clean. All match `summary.json` and `numbers.tex` except the following:

1. **Abstract "29.9% for the best"**: this is omniASR-CTC-1B (`enssplit:cer:hf-audio/omniasr-ctc-1b-v2:en` = 29.90). It is correct in `summary.json`, but it appears in no table and nowhere in the body. The body gives only janiduchamika's 31.4.
2. **Bank gap**: the text gives 1.0 (`boot:janiduchamika+LM:bank:ad`, paired −1.026), but Table I implies 1.1 (4.3 − 3.2). This is rounding, but item 18 is unfixed.
3. **Rounding only (no fix needed)**: −10.9 against 23.6 − 12.6 = 11.0; and +6.0 against 38.0 − 32.1 = 5.9.
4. **Holm**: the four claims that the correction keeps results significant are correct (all at 0.020, and SPEAK-ASR per clip at 0.047). However, stage-2 per video gives 0.054 and is not reported. Janiduchamika's bank lead, which the paper calls "better" (p = 0.005), has a Holm-adjusted p of 0.182.
5. **int8 "within 0.3 points of fp16 on every set"**: `int8lm_maxd` = 0.293 is correct, but int8 was run on only three sets (Table I shows "–" for the five public sets).

## New problems

| # | Location | Quote | Fix |
|---|---|---|---|
| N1 | §V Systems, end (body.tex) | "Audio over 28 s is split at its quietest point, identically for all GPU systems (only Omni has such clips);" | The sentence ends in a semicolon because the Qwen3 clause after it was cut. Replace ";" with ".". Note that the Table I caption says "28 S PIECES LIKE ALL SYSTEMS", but Qwen3 runs in MLX, not on a GPU, so write "all systems". |
| N2 | Abstract | "(23.6% to 11.7%) ." | Delete the space before the full stop (`abstract.tex`: `\%) .`). |
| N3 | Abstract and Table VIII | "15.4% against 29.9% for the best" | Add an omniASR-CTC-1B row to Table VIII (en 29.9, noen 12.4), or quote 31.4% (janiduchamika with our word model) as the body does. |
| N4 | §VII(ii), §VIII (also §VI-C lead-in) | "degrades least in heavy babble of a trained noise type among the systems run under noise"; "makes it degrade least of the systems we ran in heavy babble" | This is true only on bank. On SVAB at 0 dB babble, ours rises 34.5 points (8.8→43.3), while janiduchamika+WM rises 22.8 and TriLinSL+WM 25.3 (Table II). Write instead "has the lowest error in 0 dB babble (bank, one speaker; and SVAB)". This also completes item 3. |
| N5 | §V Metrics | "Over all 200 paired comparisons we report, Holm correction keeps the fine-tuning and stage-2 gains … significant" | (a) Add "; the stage-2 gain per video does not (adjusted p = 0.054)". (b) Either print the family and adjusted p-values in a supplement table (they are already in `summary.json` under `holm`), or write "all 200 paired comparisons in the released summary". |
| N6 | §I, §VI-A, §VII(iii), §VIII | "janiduchamika XLS-R with our word model is 1.0 points better than ours (p=0.005)"; "better on clean read speech" | Under the paper's own Holm correction this gives p = 0.182. Add "(not significant after Holm correction)" in §VI-A, or use "slightly better" elsewhere. This is conservative against the author's own model, but it is inconsistent with §V. |
| N7 | Abstract, §VI-D | "within 0.3 points of fp16 on every set" | "on all three sets it was run on". |
| N8 | §VI-D | "greedily it loses +1.1 points on SVAB" | "greedily it loses 1.1 points on SVAB". |
| N9 | Table II caption against Table VII | "ONLY THESE SYSTEMS WERE RUN UNDER NOISE" | Table VII also lists janiduchamika XLS-R without the word model and two seed rows. Write "ONLY THESE SYSTEMS (AND THOSE IN TABLE VII) WERE RUN UNDER NOISE". |
| N10 | Abstract, §VII(i) | "the final stage's gain on SiWild to its training data" | "to its training data and longer training" (completes item 7). |

## Residual risks

- Stars in Tables III and VI are unadjusted (the caption defines them correctly). Several starred cells do not survive Holm: word model SiWild 0.554, stage-2 data SVAB 0.128, int8 greedy SVAB 0.564, 12-layer SVAB 0.490. A reader could misread these alongside §V.
- The English/no-English split covers only the word-model versions of janiduchamika and TriLinSL. The versions without the word model are untested, but on the full set they are worse, so the "best CTC" ranking is very unlikely to change.
- Table XIII shows that 8 SiWild clips share a five-word run with the word-model corpus. The ≤0.3 bound covers this, but the §V Contamination paragraph mentions only SA-B. Comparing clean subsets against all clips mixes subset effects into the bound. The word-model gain on the clean clips and on all clips differs by at most 0.14 points (computed from `lmclean`), so the conclusion holds.
- With seven videos, video-level evidence for SPEAK-ASR's lead is weak (sign-test p = 0.125, Holm-adjusted 0.062). The paper says so, but "SPEAK-ASR … is better" in the abstract rests on the per-clip test.
- Speakers, SNR, a second annotator and scores on the 65 CC BY clips are still missing. All are disclosed.
- Not checked: the dataset card on Hugging Face, and whether the issue-tracker removal route exists.
