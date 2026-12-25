# Peer Reviewer 1: Methodology (Card #2)

Reviewer profile: statistician of ASR evaluation (paired and cluster bootstrap, multiple-comparison control, annotation protocols for small test sets).

Manuscript: "Sinhala Speech Recognition Beyond Read Speech: A Verified Noisy, Code-Switched Test Set and a Compact CTC Recogniser" (main.pdf, 11 pages; supplement.pdf, 5 pages).

What I read: main.tex, abstract.tex, body.tex, results.tex, discussion.tex, conclusion.tex, notes.tex (Appendix B), every file in tables/ that the PDF uses, supplement.tex, LIMITATIONS.md, eval/analyze.py, eval/norm.py, eval/noise_curve/make_curve.py, eval/checks/contam_*.py and their JSON outputs, eval/ytnoisy/{manifest.jsonl, verified.json, adjudicated.json, drafts.json}, eval/results/summary.json, and the stage-2 seed and ablation script (experiments/server_c/seeds/run_seeds.sh).

What I ran (all read-only, scripts in the scratchpad, `python3 -I` or `uv run ... python -I`):
- An independent re-implementation of the normaliser, Levenshtein CER and the paired bootstrap. It recomputes the SiWild, bank and SVAB CERs, the English/no-English split, the key bootstrap differences, an exact sign-flip test at video level, and the pass-1 to pass-2 reference changes from the per-clip outputs.
- Holm recomputation from `summary.json` with corrected p-values.
- A partial check of SiWild channel names against the uploaders of the SPEAK-ASR YouTube corpus, through the public Hugging Face datasets-server (read-only).

---

## 1. Overall assessment

The evaluation is more careful than most ASR papers at this venue. Every number is generated from the per-clip outputs, and I could reproduce every SiWild, bank and SVAB headline CER exactly. The comparisons are paired. Clustering by video is recognised, and a multiplicity correction is applied. Negative results (the real-noise module does nothing on SiWild; the code-switching lead is mostly spelling; SPEAK-ASR is more accurate) are reported plainly.

The problems are in how the statistics are interpreted, not in the arithmetic:
1. The video-level bootstrap p-values, which Table VII treats as evidence, cannot be trusted with seven clusters. Exact tests give p-values 30 to 150 times larger.
2. Whether a result "survives Holm" depends on a post-hoc family of 200 comparisons and on Monte-Carlo noise. In SPEAK-ASR's case, the printed adjusted p falls on the wrong side of 0.05.
3. The "drafting bias of about a tenth of a point" is not a measurement of drafting bias. The shift it reports comes from two pass-2 edits that break the paper's own transcription rule, and they cut against the two other systems shown in pass 2.

Each of these can be fixed without new training. The annotation issue needs a second, draft-free transcription of 14 minutes of audio.

---

## 2. Strengths

- S1. Single-source numbers. Text values are `\R{}` keys from `tables/numbers.tex`, which is generated from `summary.json` (timestamps: summary 15:50, numbers.tex 15:54, PDF 15:57 on 24 Dec). The numbers I spot-checked match those keys and my own recomputation (Section 4).
- S2. CER is pooled as a ratio of sums, and the bootstrap resamples (edits, letters) pairs. This is the correct bootstrap for a pooled ratio.
- S3. The noise curve is properly paired. The random generator is seeded by (draw, kind, SNR) only, so every system hears identical mixtures. The babble test resamples utterances with their three draws kept together (`boot_groups`), which correctly treats the draws as non-independent.
- S4. The ablation arm without real noise uses the same recipe as the released run: same seed, schedule, validation set and early-stopping rule (`run_seeds.sh`, `--no_real`). A self-check confirms that the noise function becomes a no-op. Checkpoint selection uses an internal clean validation split, not test data (`train.py`, l. 120-169).
- S5. The seed repeats were not cherry-picked: the released seed 0 is the worst of three on bank, both greedy (7.61 vs 7.07 and 7.21) and with the word model (4.27 vs 3.89 and 3.72).
- S6. Several useful sensitivity analyses are reported: leave-one-video-out (SPEAK-ASR's lead stays between 2.3 and 3.5 points whichever video is dropped; verified in `summary.json` `lovo`), the two sung clips removed, overlap with the word-model corpus removed, and the script-blind CER.
- S7. The int8 claim is made as an equivalence statement with interval bounds (±1.2), not just "not significant".

---

## 3. Findings

### M1 (MAJOR): Video-level bootstrap p-values and CIs from seven clusters overstate the evidence, and Table VII relies on them

Where: §V Metrics (p. 3); §VI-A (p. 3, "95% CI [−18.2, −5.2] when whole videos are resampled" and "video-level CI [−5.5, −1.2]"); Table VII rows "(videos)" (p. 8); `analyze.py` `boot_video` (l. 136-141).

What is wrong: SiWild has seven videos, with very unequal sizes (17/17/17/15/13/2/1 clips). A percentile pairs-cluster bootstrap with G = 7 is known to be anti-conservative. Its resampling distribution has few distinct support points, and it underestimates the variance by about (G−1)/G before even accounting for the skew. With seven independent units, no exact randomisation test can give a two-sided p below 2/128 = 0.0156. Yet the code reports video-level p = 0.0006 (fine-tuning), 0.0012 (stage 2), 0.0014 (SPEAK-ASR) and 0.0002 (janiduchamika + WM).

I ran an exact sign-flip randomisation test on the per-video differences in edit counts (statistic = pooled CER difference; all 128 sign patterns enumerated):

| Comparison | Video bootstrap p (paper) | Exact sign-flip p (mine) | Sign test (paper, `vsign`) |
|---|---|---|---|
| SPEAK-ASR − ours+WM | 0.0014 | 0.047 | 0.125 (6/7) |
| Fine-tuned − base (greedy) | 0.0006 | 0.0625 | 0.219 (5/6, one tie) |
| Stage 2 − stage 1 (greedy) | 0.0012 | 0.0625 | 0.453 (5/7) |
| janiduchamika+WM − ours+WM | 0.0002 | 0.031 | 0.125 (1/7) |

The per-video differences for stage 2 are [−4.0, −2.0, −2.9, +9.5, −4.3, +5.4, −2.5] points. That is not the picture a p of 0.001 suggests.

Why it matters: Table VII lists "Fine-tuned − base, greedy (videos): p 0.001, Holm 0.030", and the reader will take that as video-level significance after correction. Under any valid video-level test, nothing at video level survives a 200-comparison Holm correction: the smallest achievable adjusted p is 0.0156 × ~150 > 1. Even unadjusted, the fine-tuning and stage-2 gains are at p = 0.0625. The fine-tuning effect itself is not in doubt (−10.9 points, worse in at most one video), but the stated evidence for it is wrong. The video-level CIs for fine-tuning [−18.2, −5.2] and SPEAK-ASR [−5.5, −1.2] are probably too narrow for the same reason.

Fix:
- Replace `boot_video` p-values with an exact sign-flip (randomisation) test over videos, or a wild cluster bootstrap with Webb six-point weights.
- Get video-level CIs by inverting that test, or drop them and print the seven per-video differences (already in Table XIII), which is the most honest summary.
- In Table VII, either drop the "(videos)" rows from the Holm family or show the exact p-values. State in §V that with seven videos the smallest possible two-sided p is 0.016, so video-level tests cannot reach significance after any correction for more than three comparisons.

### M2 (MAJOR): The "survives Holm" decisions depend on a post-hoc family and on Monte-Carlo noise, and SPEAK-ASR's printed adjusted p is a low draw

Where: §V Metrics (p. 3, "adjusted p = 0.047, above 0.05 with half of ten other bootstrap seeds"); Table VII caption ("Holm correction over all 200 paired comparisons computed"); §VI-A, §VI-B; Discussion "What it does not support"; `analyze.py` l. 69-76, 337-350.

What is wrong:
1. Resolution. The bootstrap p has a floor of 1/10,000. Under Holm with M = 200, 119 comparisons sit at that floor, which forces an adjusted floor of 0.02. Near the threshold, the adjusted value is dominated by resampling noise. I reran SPEAK-ASR − ours on SiWild: seed 0 at 10k gives p = 0.0010 (as in the paper), seeds 1-10 give 0.0006-0.0020 (median ≈0.0012), and 1,000,000 resamples give p = 0.00115. Substituting 0.00115 into the paper's own family gives a Holm-adjusted p of 0.053. So the best estimate is that SPEAK-ASR's per-clip lead does not survive the paper's correction, and the printed 0.047 comes from a favourable seed.
2. Family choice. The 200-comparison family is "everything we computed". It includes about 150 comparisons no claim rests on (e.g., Lingalingeswaran vs ours on Omni), duplicate pairs (`boot:own-t2:*` is the same pair as `ablation:word model:*`, reversed; the same holds for the int8+WM rows), and it grows with every revision. The family is therefore not fixed in advance. It also matters: if Holm is applied only to the twelve comparisons of Table VII (with exact video p-values), janiduchamika + WM's bank lead over ours becomes significant (adjusted 0.038), and so does SPEAK-ASR's per-clip lead (0.010). The paper's current wording ("not significant after Holm correction" for janiduchamika on bank; "borderline" for SPEAK-ASR) is an artefact of the large family. In fairness, the arbitrariness currently works against the author's own system, but it is still arbitrary.
3. The p-value definition, `2·min(P*(d≤0), P*(d≥0))`, inverts the percentile interval. It is not a test under a null-centred distribution. It is acceptable as a "probability of improvement" in the sense of Bisani and Ney, but should be described that way.

Why it matters: the paper uses "survives / does not survive Holm" to decide which sentences say "better" and which say "level" or "not significant". As implemented, those decisions are not reproducible across seeds and not pre-specified.

Fix:
- Run 10^6 resamples (cheap: 82-9,292 clips), or report Monte-Carlo standard errors.
- Pre-specify a primary family, namely the comparisons that back sentences in the abstract and discussion (roughly the twelve rows of Table VII), and apply Holm to it. Report everything else as exploratory, without significance language.
- Word the text from the primary-family result. For SPEAK-ASR, "2.9 points lower CER (95% CI [−4.9, −1.1] over clips; not significant at video level)" works whatever the family.
- Treat both directions the same: if janiduchamika's bank lead is significant in the primary family, say so.

### M3 (MAJOR): The "drafting bias of about a tenth of a point" is not a measurement of drafting bias; pass-2 edits break the stated rule and favour the annotator's system

Where: §III Transcription (p. 2, "so that pass 1's bias towards its drafting system can be measured; it is about a tenth of a point"); §VI-A ("about a tenth of a point"); Appendix B "Drafting bias" and "Consistency"; LIMITATIONS.md.

What I verified:
- The pass-1 drafts (`ytnoisy/drafts.json`) are identical, character for character, to the SPEAK-ASR hypotheses that are scored, for all 82 kept clips. The references were made by editing exactly the output being evaluated. 79 of 82 clips were edited (`verified.json`: 79 fixed, 3 correct, 46 music, 2 unclear, as the paper states).
- Pass 2 changed only 6 of 82 references (0.2% of letters). In all 6, SPEAK-ASR's edit count against the reference went up (total 77 → 90 edits) and janiduchamika's went up overall (191 → 199). Ours went down in 5 of 6 (114 → 111). Two of the six changes respell loanwords that pass 1 had written as pronounced (ඉස්පයිසි → *spicy*, ටේස්ට් → *taste*; clips 1lDUfJzR1Fg_00247 and _00384). The paper's own rule (§III) is that "a loanword said the Sinhala way … [is written] in Sinhala script", and the prothetic *is-* in ඉස්පයිසි is exactly the Sinhala way. These two edits alone add 9 edits to SPEAK-ASR and 10 to janiduchamika, against −1 for ours. The other four edits are neutral typo fixes (e.g. 1880 → 1980, රුමයක් → උරුමයක්).
- The annotator is the author of the compared system. In pass 2 the three hypotheses were shown in random order "without names", but the author knows his own model's output style well (character-level CTC errors, Latin spellings), and nothing checks whether he could tell the three apart.

What is wrong: the comparison of "CER against pass-1 vs pass-2 references" measures what pass 2 changed, not the bias pass 1 contains. Pass 2 starts from the pass-1 text and only highlights words where one of three systems disagrees, so anchoring that both passes share is invisible to it (Appendix B concedes this in its last clause). The 0.1-point shift that is measured is almost entirely the two rule-breaking respellings. That is a bias introduced in pass 2, in the annotator's favour, not drafting bias removed. A further unexamined channel: the 48 pass-1 rejections were decided with the SPEAK-ASR draft on screen. The two videos with the heaviest rejection (15/16 and 10/12 rejected) kept only the two sung clips, where SPEAK-ASR scores 0.0% and 6.3% and ours 95.2% and 35.6% (Table XIII). One of those references "keeps SPEAK-ASR's misheard draft" (Appendix B).

Why it matters: the SPEAK-ASR vs ours comparison is the paper's main honest concession, and the drafting procedure affects it in both directions by unknown amounts. Calling pass 2 a measurement of draft bias implies a bound the data cannot give.

Fix:
1. Revert the two respellings to the pass-1 Sinhala spellings, as the stated rule requires, or score both forms as correct, and regenerate.
2. Reword §III and Appendix B. Something like: "Pass 2 changed 6 references; scores moved by at most 0.1 point, mostly through two loanword respellings. This does not measure anchoring to the pass-1 drafts, which needs an independent transcription."
3. The real fix is cheap: have a second native speaker transcribe all 82 clips (14.2 min) from scratch, with no draft and no hypotheses. Report each system's CER against those references, CER between the two reference sets, and SPEAK-ASR's lead under both. Even a random half of the clips would bound the anchoring effect.
4. State in §III that rejections were made with the SPEAK-ASR draft visible. Report how many rejected clips the draft got badly wrong, or re-judge rejections blind on audio only.

### M4 (MAJOR): The contamination marks in Table I are inconsistent and leave out in-domain training

Where: Table I caption and marks (p. 4); §V Contamination (p. 2); Table XII (full_sets); §VI-B ("SA-B thus measures training overlap for these baselines and generalisation for ours").

What is wrong:
1. Undisclosed training data is handled unevenly. SinhaSpeech gets ‡ ("private training data, overlap likely") on YouTube. TriLinSL and Qwen3, which §VI-B says "do not disclose enough about their training data to rule out overlap", get no mark on SA-B, where they rank 2nd-4th.
2. Qwen3's overlap with the YouTube test may be stronger than †. Table XII says "Qwen3 trained on both splits, re-split by channel". If Qwen3 merged the SPEAK-ASR train and test splits and re-split them, some YouTube *test clips themselves* may be in its training data, which is stronger than "other clips of its videos". I could not verify this.
3. In-domain training-split use is not marked. Ours trained on the CS train split (speakers and sentences are disjoint, which I verified in `contam_public.json`: exact_sentence_in_train = 0) and on the Omnilingual train split, and is bold on both columns (CS 3.2 vs 10.0 next best; Omni 8.5). The omniASR models also trained on the Omnilingual corpus. On SA-B, ours trained on 176.9 h of the same OpenSLR-52 corpus (same recording set-up and prompt style), excluding only SA-B's speakers and sentences. That is within-corpus generalisation to new speakers and sentences, not "generalisation" in the sense the sentence implies.
4. Speaker overlap between the Omnilingual train and test splits is not checked (`contam_public.py` covers YouTube, CS and SA-B only).

Why it matters: Table I is the table readers will quote. Bold entries in columns where only our system trained on the same corpus will be read as generalisation wins.

Fix:
- Add a third mark (e.g. §: "trained on this corpus's train split; test speakers/sentences disjoint") for ours and stage 1 on CS, Omni and SA-B, and for omniASR on Omni.
- Give TriLinSL and Qwen3 ‡ on SA-B, or explain why not.
- Check the Qwen3 card and, if test clips may be included, mark Qwen3 on YouTube more strongly than †.
- Change "generalisation for ours" to "new-speaker, new-sentence generalisation within OpenSLR-52 for ours".
- Add an Omni speaker-overlap check.

### M5 (MINOR): The SiWild contamination check is narrower than the text claims, and its "uploaders" field is a no-op

Where: §III ("No video appears in any training list we could inspect"); Table XII "none: no source video in any training list we could check"; `eval/checks/contam_siwild.py`, l. 21.

What is wrong: the released check compares SiWild video IDs only against the SPEAK-ASR YouTube corpus. The uploader comparison is written `uploaders=sorted(set(d["uploader"]))[:0]`, which always returns an empty list. So the `"uploaders": []` entries in `contam_siwild.json` look like a passed channel check but test nothing. Channel overlap means speaker overlap, which matters more than video overlap. No released script checks SiWild against our own stage-2 podcast list or the YODAS2 segments.

What I checked: (a) In 2,700 of the 3,229 SPEAK-ASR YouTube train rows (32 distinct uploaders; the remaining pages failed to download), no SiWild channel appears. That is partial evidence of no channel overlap. (b) No SiWild video ID appears in the local YODAS2 `si000` text shards. (c) The local YODAS2 shard contains a video (UKRD3UsCYRU) whose captions say "annnd this is nadija", probably the same creator as the SiWild source *its.nadija*. I could not tell whether any of the 68 YODAS rows used in stage 2 come from it (they are Sinhala text and that video's captions are English, so probably not). Unverified. Also, choosing CC BY videos is the same criterion YODAS uses to crawl, so systems trained on YODAS-like crawls are at higher risk on SiWild's six CC BY videos than on the news programme.

Fix: remove the `[:0]` and rerun the channel check on all SPEAK-ASR splits. Add checks of SiWild video IDs and channels against the stage-2 podcast list and the YODAS2 Sinhala manifest (video IDs are in the YODAS keys). Say in §III which lists were checked at video level and which at channel level.

### M6 (MINOR): The ablation is a path decomposition labelled as a factorial design; its attributions should say so

Where: Table III rows "real-noise module only" and "stage-2 data only" (p. 4); §VI-D; Discussion (i); abstract ("an ablation ties ... the final stage's gain on SiWild to its new data and longer training").

What is wrong: there are three arms: stage 1, stage 2 without noise, and stage 2 with noise. "Stage-2 data only" (−3.2) plus "real-noise module only" (+0.3) equals "stage 2 − stage 1" (−2.9) by construction. There is no arm with the module but without the new data, so "module only" means "adding the module, given the stage-2 data", and the interaction cannot be estimated. The "data" arm changes three things at once: new conversational data (including 3.4 h of SPEAK-ASR pseudo-labels), OpenSLR-52 replay, and 20,000 more updates. The abstract's "new data and longer training" is fair, but the table labels are not.

Single runs: stage 1 and the no-noise arm were trained once, and seed variance was measured only for the stage-2 recipe, with three seeds. An s.d. from three runs is very imprecise (its 95% interval runs from about 0.5× to 6× the estimate). The bootstrap intervals in Table III cover only test-set sampling, not training variance. With seed s.d. ≤0.3 on SiWild and bank, the −3.2 and −2.9 gains and the 0 dB babble effect (63.4 without the module vs 36.1/36.7/37.0 across seeds with it) are far outside run variation, so the main attributions hold. The bank "real-noise only" +0.5 [+0.0, +1.0] is within about 1.5× the s.d. of a difference between two runs, and the text rightly calls it nothing.

Fix: relabel the Table III rows as "+ real-noise module (given stage-2 data)" and "stage-2 data, replay and +20k updates, without module". In §VI-D, add one sentence saying that the stage-2 data arm includes SPEAK-ASR pseudo-labels, so part of the SiWild stage-2 gain may be distillation from the system that leads on SiWild. Say that the CIs exclude training variance, and give the seed s.d. next to the single-run rows.

### M7 (MINOR): The noise curve tests the training augmenter on held-out files; some wording goes beyond that

Where: §V Test sets; §VI-C (p. 3, "noise files no system trained on"; "TriLinSL ... stays ahead of ours on bank speech at every SNR"); Table II caption; abstract.

What is wrong:
1. The test generator matches the training augmenter: the same MUSAN corpus, the same 3-6-speaker babble built from MUSAN speech (LibriVox and US-government recordings, English), and SNRs inside the 0-20 dB training range. The split is by file, not by source or speaker, so held-out babble files may share talkers with training files. The abstract and §VI-C caveat ("a noise type seen in training") is honest, but the result is closer to "in-distribution augmentation, unseen files" than "held-out noise".
2. "Noise files no system trained on" cannot be verified for the baselines, since MUSAN is a common augmentation corpus and their recipes are not disclosed. It can be stated only for our system.
3. The noise claims rest on one human speaker (bank) and one synthetic voice (SVAB). The bootstrap over 100 utterances supports conclusions about that speaker only, as the abstract correctly says.
4. "Ahead at every SNR" in noise and music is not tested. At 20 dB the gaps are 0.8 points (noise) and 0.8 points (music), within the draw-to-draw s.d. of 0.1-0.3 combined with utterance sampling.
5. SNR is computed on whole-clip power, including silences, so nominal SNRs are not comparable between bank (natural pauses) and SVAB (TTS).

Fix: say "held-out files from the same noise corpora and generator as our training"; limit "no system trained on" to ours; test or soften "at every SNR"; note the SNR definition; and, if possible, add one truly unseen noise type (e.g. DEMAND or real street recordings) to support any claim about robustness beyond the training augmenter.

### M8 (MINOR): Significance marks and wording in places do not follow the adjusted results

Where and what:
- Table III asterisks mean "95% unadjusted interval excludes zero", but §V says Holm decides. Of the Table III starred cells, `ablation:word model:siwild` (Holm 0.55), `int8 greedy svab` (0.56), `12-layer svab` (0.49) and `stage-2 data svab` (0.13) do not survive. §VI-D says "the word model helps on every set except Omni" and "greedily it loses 1.1 points on SVAB" as if both were established. Fix: add a second mark for comparisons that survive the primary-family correction, and hedge those two sentences.
- "Level" is used for non-significant differences: janiduchamika no-EN p = 0.93, CI [−1.7, +1.5]; Qwen3 on SVAB p = 0.108; TriLinSL on bank. Absence of evidence is not equivalence. Fix: give the CI ("within ±1.7 points") instead of "level", as the paper already does well for int8.
- The abstract says "within 0.3 points of fp16" as if it were a bound. 0.3 is the largest observed difference, and the intervals reach ±1.2 (SVAB). Fix: "observed differences ≤0.3 points (95% CIs within ±1.2)".

### M9 (MINOR): The Holm family's description is inaccurate

Where: Table VII caption ("all 200 paired comparisons computed (all listed in the released summary.json)"); §V.

What is wrong: several computed comparisons are outside the family, while duplicates are inside. Outside: `enssplit.boot_tri_noen`, `enssplit.boot_ft_noen` (behind "fine-tuning cuts ... by a third" on no-EN clips), `nosong` SPEAK-ASR − ours (p = 0.006, quoted with its CI in §III), the babble bootstraps for janiduchamika and SPEAK-ASR at 0 and 5 dB, and the five sign tests. Inside as duplicates: `boot:own-t2:*` vs `ablation:word model:*`, and the int8+WM pair.

Fix: once M2 is resolved, describe the family exactly, remove duplicates, and either include or explicitly exclude the comparisons cited in the text.

---

## 4. Verification of numbers (independent recomputation)

I wrote my own normaliser (following `norm.py`), Levenshtein and bootstrap, and recomputed from `results_siwild.json`, `results_indep.json`, `results_lm_siwild.json`, `results_lm_indep.json`, the SiWild manifest and `adjudicated.json`.

| Quantity | Paper / numbers.tex | Recomputed |
|---|---|---|
| SiWild CER: ours + WM / greedy | 11.7 / 12.6 | 11.70 / 12.61 |
| SiWild CER: SPEAK-ASR / base / stage 1 | 8.8 / 23.6 / 15.5 | 8.84 / 23.55 / 15.49 |
| SiWild CER: janiduchamika+WM / TriLinSL+WM | 18.5 / 19.6 | 18.45 / 19.57 |
| Bank: ours+WM / janiduchamika+WM / TriLinSL+WM / SPEAK | 4.3 / 3.2 / 3.7 / 6.0 | 4.27 / 3.24 / 3.67 / 6.04 |
| SVAB: ours+WM / greedy / SPEAK / base | 8.8 / 11.3 / 21.9 / 37.8 | 8.80 / 11.30 / 21.95 / 37.76 |
| EN / no-EN clips; ours+WM no-EN / EN; janidu+WM no-EN / EN | 34/48; 9.0/15.4; 8.9/31.4 | 34/48; 8.98/15.37; 8.88/31.39 |
| Base → ours greedy on no-EN ("by a third") | 15.3 → 10.4 | 15.29 → 10.37 (−32%) |
| SPEAK − ours, SiWild, clip bootstrap (seed 0, 10k) | −2.9, p 0.001 | −2.86 [−4.87, −1.05], p 0.0010 |
| Same, 10^6 resamples | n/a | p = 0.00115 → Holm 0.053 in the paper's family |
| janiduchamika+WM − ours, bank | p 0.005 | −1.03 [−1.88, −0.26], p 0.0048 |
| janiduchamika+WM − ours, no-EN | p 0.927 | −0.10 [−1.73, +1.50], p 0.927 |
| Pass 2 changed / letters | 6 / 0.2% | 6 clips; see M3 for direction |
| Pass-1 outcomes | 3 accepted, 79 corrected, 46 music, 2 unclear | same (`verified.json`) |
| Seeds, largest s.d. (SVAB + WM) | 0.5 | 0.53 (8.80, 9.34, 8.27) |
| SA-B items in SPEAK-ASR's OpenSLR train split | 7,473 | 7,473 (`contam_sabench_ids.json`; note `contam_public.json` reports `file_ids_also_in_train: 0` because of an ID-prefix mismatch, "slr52_" vs bare ID, which the separate script fixes) |

The `\R{}` values in the PDF agree with `numbers.tex`, and `numbers.tex` agrees with `summary.json` for every key I sampled (holm:m, holm:adj values, vboot CIs, nosong, int8lm_maxd/maxci, n_sabench_clean, lmclean_maxdiff, seeds). I found no discrepancy between the text, the tables and the released outputs. Not recomputed: public-split CERs (SA-B etc.), the noise-curve means, Lambda and speed figures.

---

## 5. Note outside this seat's scope (for the editor)

The brief says SCSE is double-blind. main.pdf carries the author's name, e-mail, ORCID and `pdfauthor`, and named GitHub and Hugging Face URLs. The supplement also names the author. If submitted as is, this blocks double-blind submission. Another seat will presumably cover it.

---

## 6. Questions to the author

1. Does the Qwen3-ASR Sinhala training data include SPEAK-ASR YouTube *test* clips (the "re-split by channel" in Table XII)?
2. Were the 48 pass-1 rejections decided with the draft visible? How many of the rejected clips did the draft transcribe acceptably?
3. Which lists were the SiWild videos checked against at video level and at channel level? Was the stage-2 podcast list (46 videos) checked?
4. Will a second, draft-free transcription of SiWild (or a random half) be possible before submission?

---

## 7. Recommendation

**Major revision.**

The data, code and arithmetic are sound and reproducible. The required changes are to the statistical interpretation (an exact video-level test, a pre-specified Holm family with enough resamples, and wording that follows from them), to the contamination marks in Table I, and to the transcription protocol (revert the two rule-breaking respellings, reword the "draft bias" claim, and ideally add a draft-free second transcription of the 14-minute test set). None of this needs retraining.

3-line summary:
- Every SiWild, bank and SVAB headline number reproduces exactly from the per-clip outputs, and the paired, pooled-ratio bootstrap is implemented correctly.
- With seven videos the video-level bootstrap p-values are invalid (exact tests give 0.03-0.06, not 0.001), and the Holm "survives / borderline" calls depend on a post-hoc 200-comparison family and Monte-Carlo noise (SPEAK-ASR's adjusted p is 0.053 with 10^6 resamples, not 0.047).
- The "tenth-of-a-point drafting bias" is really two pass-2 respellings that break the paper's own loanword rule and favour the annotator's system. Pass-1 references were edited from exactly the scored SPEAK-ASR output, so a draft-free second transcription is needed. Table I also needs consistent marks for undisclosed and in-domain training data.
