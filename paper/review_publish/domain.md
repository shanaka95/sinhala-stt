# Peer Reviewer 2 (Domain): Report

Seat: researcher in low-resource and South Asian ASR (self-supervised encoders, CTC with n-gram decoding, code-switched ASR).
Manuscript: "Sinhala Speech Recognition Beyond Read Speech: A Verified Noisy, Code-Switched Test Set and a Compact CTC Recogniser" (main.pdf, 11 pp. incl. appendix; supplement.pdf 5 pp.).
What I read: main.tex, abstract, body, results, discussion, conclusion, notes, all tables in the PDF (Tables I-XV), the supplement and refs.bib. I also checked eval/norm.py (`skel`), eval/analyze.py (`latin`, the EN split), experiments/server_c/bench_lm.py and bench.py (baseline decoding), results/summary.json (incl. the `grid` and `latin_nocareer` keys), and results/siwild_latin_tokens.tsv.
Recomputation: I re-scored the released per-clip outputs with the authors' own loaders and `norm`/`skel` functions (my script is /private/tmp/claude-502/s/782359260099/scratchpad/rev/sk.py; it reproduces the paper's CER and script-blind values exactly: 11.7/8.8/18.5 CER and 7.9/6.6/8.6 script-blind on SiWild for ours/SPEAK-ASR/janiduchamika+WM).

## Summary of the submission

The paper releases SiWild (82 noisy YouTube clips, 34 with English words, two-pass transcription by one annotator) and compares 11 public Sinhala recognisers with the authors' fine-tuned omniASR-CTC-300M model. It states the training overlap of every system with every test set. It also reports a two-stage recipe with real-noise mixing, a 4-gram KenLM, an int8 CPU build and a 12-layer distilled variant. The paper is unusually candid about where it loses: SPEAK-ASR Whisper-medium is better on SiWild, CTC baselines with the authors' word model are level or better on clean read speech, and the code-switching lead is said to be "mostly a spelling convention".

## Strengths

- Contamination accounting (Table XIV and §V) is careful and rare for Sinhala. Naming SA-B overlap for SPEAK-ASR (7,473 utterances) and heymeowcat, and adding "SA-B clean", is useful to the community.
- The authors gave the CTC baselines their own word model. They also tested beam search for two Whisper models (Table VI: SPEAK-ASR beam 5 vs greedy is +0.0 on SiWild). These are fair choices.
- Strong statistics for the field: paired bootstrap, video-level resampling, Holm correction, three stage-2 seeds, and a measured drafting bias.
- Every system's per-clip output and the Latin-token list are released, so the code-switching analysis can be audited. I used them to audit it below.
- The ablation that ties noise robustness to the real-noise module (Table VIII: 0 dB babble 63.4% without the module vs 36.1% with it) is clean and convincing.

## Findings

### F1 (MAJOR): The script-blind analysis does not support "our code-switching lead is mostly the spelling convention"
Where: §VI-E (p. 4), abstract last sentences, §VII "What it does not support", Table IX.

What is wrong. §VI-E compares whole-set script-blind CER (SiWild: SPEAK-ASR 6.6 vs ours 7.9) and concludes the lead on code-switched speech is mostly spelling. But whole-set script-blind CER mixes the 34 English clips with the 48 clips that have no English, where script cannot matter. When I split it with the authors' own `skel` function and released outputs:

| System | CER no-EN (48) | CER EN (34) | script-blind no-EN | script-blind EN |
|---|---|---|---|---|
| Ours + WM | 9.0 | 15.4 | 6.8 | 9.6 |
| SPEAK-ASR | 5.8 | 12.9 | 4.9 | 9.2 |
| janiduchamika + WM | 8.9 | 31.4 | 5.4 | 13.4 |
| omniASR-CTC-300M base | 15.3 | 34.7 | 9.0 | 15.6 |
| Qwen3-ASR Sinhala | 13.8 | 25.5 | 8.6 | 14.7 |

(The CER columns match Table IX. The script-blind split is my recomputation.)

Two consequences:
1. Against SPEAK-ASR there is no code-switching lead to explain on SiWild. SPEAK-ASR is better on the EN clips in plain CER (12.9 vs 15.4), and the two are nearly equal on script-blind EN (9.2 vs 9.6). Almost all of the 6.6-vs-7.9 gap comes from the no-EN clips (4.9 vs 6.8). SPEAK-ASR also keeps more English in Latin script on SiWild than ours does (EN recall 74 vs 50; without the career talk, 71 vs 33, Table IX caption). The SVAB result is different, but SVAB is synthetic (see F2).
2. Against the CTC baselines, a script-blind advantage remains on EN clips: 9.6 for ours vs 13.4 for janiduchamika+WM. On no-EN clips the sign reverses (6.8 vs 5.4). That is a swing of about 5 skeleton points in our model's favour on exactly the clips with English. So the data point the other way from the paper's claim: part of the lead over CTC models looks like better recognition of code-switched speech, not only spelling. The baseline vocabularies explain part of it. janiduchamika's vocab.json (81 symbols) has no Latin letters, so it can never match a Latin reference token, and EN recall 0 for both CTC fine-tunes reflects that.

Why it matters. The abstract's last claim and the "we do not claim our model hears English words better" disclaimer both rest on this analysis. As written, the analysis neither shows nor refutes it.

Fix. Report script-blind CER separately for EN and no-EN clips (one extra column pair in Table IX). Compare each system against its own no-EN script-blind level, or better, use the token-level analysis in F2. Then rewrite §VI-E and the abstract. Suggested wording: "On SiWild, SPEAK-ASR is better on clips with English in both spellings. Against the CTC models, which cannot emit Latin letters, about X of our lead on English clips is spelling and the rest remains after script is removed."

### F2 (MAJOR): The script-blind CER is too coarse to stand in for a code-switching measure, and the paper compares it across scales
Where: §V Metrics; §VI-E ("the CTC baselines' SVAB error falls from about 40% to about 10%"); Tables V and IX.

What is wrong.
- `skel` (eval/norm.py) drops every vowel and vowel sign, plus r, y, spaces and repeated letters. A reference keeps only about 40% of its characters (SiWild: 4,048 skeleton characters vs 10,249 normalised characters). In Sinhala, tense, person, case and definiteness are largely carried by vowels (e.g. ගත්තා / ගත්තේ). The metric therefore forgives morphological errors for every system on every clip, not only script differences. That is why rankings move on the no-EN clips (F1), where script plays no part.
- On SVAB it cannot tell a non-fine-tuned model from the fine-tuned one: base omniASR-CTC-300M 6.5 = ours 6.5, Qwen3 6.4 (Table V).
- Digits and number words are not reconciled. The SVAB reference "11ට" collapses to "1t", while a base hypothesis "කොළහට" becomes "klht".
- The English side uses CMUdict consonants with a rough fallback. It has not been checked against human judgement, unlike the transliteration metrics in [47], which keep vowels.
- "Falls from about 40% to about 10%" compares CER with a quantity the paper itself says is "not on the CER scale".

Fix. Use a token-level, script-normalised measure rather than a whole-utterance skeleton. Either (a) transliterate only the Latin tokens of reference and hypothesis into Sinhala script, or both sides into one romanisation, and compute ordinary CER. This is the transliteration-optimised error rate of Emond et al. (SLT 2018), developed for Indic code-mixed speech. Or (b) score an error rate restricted to the English tokens and their aligned hypothesis spans (PIER, Ugan et al., ICASSP 2025). Keep the skeleton only as a secondary check, and drop the 40%-to-10% sentence or restate it within one metric.

### F3 (MAJOR): The English-vs-loanword spelling convention is subjective, partly violated in the scored references, and decides the EN-clip comparison
Where: §III Transcription; Appendix B "Consistency"; §VI-E; Table IX.

What is wrong.
- The rule (English said as English → Latin; loanword said the Sinhala way → Sinhala script, "decided word by word without a fixed list") is perceptual. It was applied by one annotator who also built the only system trained explicitly to emit Latin (LibriSpeech dev sets in stage 1, a Latin-plus-Sinhala head). There is no agreement figure.
- The released token list contains many words that Sinhala media routinely write in Sinhala script: taxi, video, room, pool, lobby, restaurant, top, table, price. Where each one falls changes CER for every system that writes Sinhala script.
- Appendix B says pass 2 respelt two loanwords said the Sinhala way as English "spicy" and "taste", against the paper's own rule. Both are still in results/siwild_latin_tokens.tsv, so the scored references keep known rule violations.
- The convention is not neutral across baselines. It matches SPEAK-ASR's own YouTube training corpus (12.0% of words in that test split's references contain Latin letters, by my count from pub_manifest.jsonl). Omnilingual's references contain none (0 of 13,042 words), and the CTC fine-tunes cannot output Latin. So the convention helps ours and SPEAK-ASR against everyone else, which is the EN-clip comparison in the abstract (15.4 vs 29.9).

Fix. (1) Revert "spicy" and "taste" to the Sinhala-script forms the rule requires, or report the effect of keeping them. (2) Give each Latin token in SiWild an accepted Sinhala-script alternative and score with both forms allowed, as a multi-reference or lattice CER. Report CER on the EN clips under "Latin only", "Sinhala only" and "either" conventions. This needs a short list of alternatives, not new audio work. (3) State in §III which convention each public test set uses. These are the same numbers I counted above, and they support the conclusion's call for test sets that state their conventions.

### F4 (MAJOR): Two baselines cannot be retrieved publicly; one of them anchors a robustness claim
Where: §V Systems; refs [43], [45]; §VI-C; §VII.

What is wrong. On 25 Dec 2026, `huggingface.co/TriLinSL/w2v-bert-2.0-sinhala-30h` returned HTTP 401 / "Invalid username or password", meaning the repo is private, gated or deleted. The TriLinSL organisation is still listed, with a different model. `Lingalingeswaran/whisper-small-sinhala` (either case) is also not public, and the author's public model list has no such repo. TriLinSL+WM is the system the paper concedes is "better in noise and music on bank speech" (§VII), and it is the 0 dB babble comparison that survives Holm correction (Table VII).

Fix. Give the exact revision hash for every Hub baseline. State in §V or Table XIV which baselines are no longer public at submission. If TriLinSL cannot be retrieved, say that its numbers rest on the released per-clip outputs alone.

### F5 (MINOR): The bibliography has wrong years, unpublished versions and casing errors
I checked all 53 refs.bib entries (51 of them cited) against Crossref, arXiv, ACL Anthology, ICLR proceedings or the Hugging Face API. Every cited work exists, and all DOIs resolve to the stated title, authors and pages (Kjartansson, Karunathilaka, MUCS, Vistaar, FLEURS, XLS-R, YODAS, Ishakian, Wu, DistilHuBERT, Bisani, Ko ×2, CTC, LibriSpeech, IndicWav2vec). All 12 arXiv IDs match title, authors and year. The Sinhala-specific papers (Gamage ICON 2021 pp. 213-219; Warusawithana LREC 2022 pp. 5107-5113) are correct. Entries that need correcting:

| Key | Problem | Correct value |
|---|---|---|
| hf_cs | year 2025 | repo created 2026-10-13 → 2026 |
| hf_svab | year 2025 | repo created 2026-12-11 → 2026 |
| hf_bank | year 2024 | repo created 2025-02-26 → 2025 |
| hf_smallwhisper | year 2025 | SinhaSpeech run12-best created 2026-10-14; heymeowcat created 2026-12-01 → 2026; Lingalingeswaran repo not public (unverifiable) |
| hf_smallwhisper (rendered [43]) | IEEEtran lower-cases "SinhaSpeech" → "Sinhaspeech" and "Lingalingeswaran" → "lingalingeswaran" | wrap the IDs in braces |
| hf_trilin | repo not publicly accessible (HTTP 401) | unverifiable; see F4 |
| hamed2022csmetrics | cited as arXiv only | published: Proc. IEEE SLT 2022, DOI 10.1109/SLT54892.2023.10023181 |
| shah2025srb | arXiv 2024 (key says 2025) | published: Proc. ICLR 2025 |
| javed2024indicvoices | cited as arXiv only | Findings of ACL 2024, pp. 10740-10782, DOI 10.18653/v1/2024.findings-acl.639 |
| qwen3asr2026 | author "Qwen Team" | arXiv lists named authors (X. Shi, X. Wang, Z. Guo, ...); "X. Shi et al." is more accurate |
| li2023yodas | pages missing | pp. 1-8 |
| watanabe2020chime6, gandhi2023distil | in refs.bib but never cited | harmless with BibTeX; delete for tidiness |

Descriptions of cited works in §II are accurate. I checked the central one directly: the 2026 review [2] does state (gap G6) that "None of the peer-reviewed articles reports the performance of any Sinhala model on noisy data", and lists the lack of an annotated Sinhala-English code-switched speech corpus (G1). The Google FLEURS dataset has 102 language folders, with bn_in, ne_np, ta_in and ur_pk but no si_lk, so "FLEURS does not include Sinhala" is correct. MUCS 2021 is Hindi-/Bengali-English, ASCEND is Mandarin-English, and CS-FLEURS is mostly TTS-generated pairs: all described correctly. One mismatch: DistilHuBERT [31] distils hidden layers into a small student. The paper's method (drop the layers whose removal raises CTC loss least, then distil) is closer to structured pruning or layer dropping. See DPHuBERT below.

### F6 (MINOR): The related work misses prior Sinhala ASR and the main code-switching precedents
Where: §II.
- Prior Sinhala ASR stops at three papers. Missing: Manamperi et al. (MERCon 2018), Sinhala ASR over mobile-phone IVR with 8 kHz telephony and noise, which is directly relevant to the stage-2 μ-law/8 kHz augmentation; and Gamage et al. (ICTer journal 2024), the end-to-end follow-up.
- The script-blind metric has a direct Indic precedent, transliteration-optimised WER (Emond et al., SLT 2018), and a code-switching-focused metric exists (PIER, ICASSP 2025). Both should be cited where the metric is introduced.
- The canonical spontaneous code-switching corpus, SEAME, is missing from the benchmarks sentence.
- For "Whisper baselines ran without a word model" (§VII), cite n-gram fusion for Whisper (Whisper-LM, 2025), so readers see it is feasible.
- Indian-language benchmarks: IndicSUPERB/Kathbath (AAAI 2023) could join Vistaar and IndicVoices.
Fix: add the references in the block at the end (space can come from shortening the serverless discussion).

### F7 (MINOR): The baseline set is mostly fair; a few points need stating
Where: §V Systems; §VII.
- **CTC baselines with our word model.** They use α=β=0.5, tuned for our model (bench_lm.py). summary.json → `grid` shows that tuning on the test set changes all three systems by at most about 1 point (SiWild: ours 11.7→11.0, TriLinSL 19.6→18.6, janiduchamika 18.5→18.3), so the shared setting is fair. Say this in one sentence; it pre-empts an obvious objection.
- **Whisper greedy without a word model.** This is acknowledged. For the main comparison it is conservative: an LM could only widen SPEAK-ASR's lead, and beam 5 does not change it (Table VI). bench.py also runs Whisper with no temperature or compression-ratio fallback and no repetition control. Lingalingeswaran's WER of 106.5% on YT-noisy (Table X) suggests runaway repetition. State the generation settings (language=si, task=transcribe, greedy, max_new_tokens=440, no fallback) in §V, and note that the reference Whisper decoder's fallback was not used.
- **Qwen3 8-bit MLX.** On the Hub the only Nerdstorm releases are the 8-bit MLX and an OpenVINO build; no full-precision model is public. Say so, so readers do not see a quantisation handicap. Also note that Qwen3 is the only baseline run on a different backend (Apple GPU).
- **Base model script confusion.** omniASR-CTC-300M writes other Indic scripts in 81.8% of SA-B outputs but only 1.2% on SiWild (summary.json → `foreign`). The "halves the base model's CER" claim on SiWild is therefore fair. On SA-B and CS, "large gains on every set" largely reflects language-ID failure. A base model with its logits masked to the 118 retained symbols would separate the two cheaply.

### F8 (MINOR): The EN recall definition flatters systems that emit Latin, and one video dominates it
Where: §V Metrics; Tables V and IX.
`latin()` in analyze.py counts a reference English word as recalled if it appears anywhere in the hypothesis word set. Matching is position-free and there is no precision term, so a system that over-emits Latin gains recall at no cost. 17 of the 34 EN clips come from one career talk, and without that video the ranking flips (ours 33 vs SPEAK-ASR 71). Fix: report EN precision (Latin hypothesis tokens that match a reference English token) alongside recall. Add a video-clustered interval, and a bootstrap p-value for ours vs janiduchamika+WM on the EN clips: summary.json has `boot_janidu_noen` but no EN counterpart.

### F9 (MINOR): The 12-layer cost is confounded with the missing stage 2
Where: §IV "Word model and builds"; §VI-D; Table III row "12 − 24 layers".
The row compares the 12-layer model, distilled from stage 1, with the stage-2 24-layer model. Against its own teacher (stage 1, greedy; Table V), the 12-layer int8 greedy model costs only +0.9 (SiWild 16.4 vs 15.5), +0.2 (bank 10.1 vs 9.9) and +0.5 (SVAB 14.9 vs 14.4). These differences include an int8 effect of about 0.1. So most of the "2.5-3.7 points" is the missing stage 2, not depth. Fix: report 12-layer vs stage 1 in Table III, or distil from stage 2. Also state the distillation loss (logits, hidden states or both) and the layer-selection criterion in one line.

### F10 (MINOR): Recipe details missing for reproduction
Where: §IV.
- Stage 2 keeps "the best checkpoint (step 19,000)" without naming the selection set. Is it the same held-out parliament and podcast clips used for α and β? Say so.
- The head copies existing rows, which is reasonable and standard. Say how new rows (if any) are initialised.
- Text normalisation removes ZWJ. That is fine for scoring, but the released recogniser then cannot produce the standard Unicode forms of rakaransaya and yansaya (e.g. ක්‍ර, ශ්‍රී). Its transcripts render differently from standard Sinhala text in common fonts. Mention this as a deployment caveat, or restore ZWJ in post-processing.
- Stage-2 pseudo-labels (3.4 h from SPEAK-ASR) with agreement filtering is standard noisy-student practice. Name it as such and note the confirmation-bias risk. The paper already notes the distillation.

### Checks that passed
- Abstract and body numbers match Tables I, II, V, IX and summary.json (e.g. EN 15.4 vs 29.9 for omniASR-CTC-1B; no-EN 9.0 vs 8.9; 0 dB babble 32.1 vs 38.0).
- I checked every public Hub baseline's last-modified date. All are before the news video's 21 Dec 2026 upload; TriLinSL and Lingalingeswaran could not be checked. So "after every baseline was released" holds for the systems I could reach.
- The recogniser recipe (SSL encoder + new CTC head, two-stage fine-tuning, MUSAN/RIR/codec augmentation, 4-gram KenLM via pyctcdecode, int8 ONNX) is standard and well justified by the ablations. The novelty lies in the evaluation, not the recipe, and the paper frames it that way.

## Suggested references

```yaml suggested-references
- title: "Transliteration Based Approaches to Improve Code-Switched Speech Recognition Performance"
  authors: "Jesse Emond, Bhuvana Ramabhadran, Brian Roark, Pedro Moreno, Min Ma"
  year: 2018
  venue: "Proc. IEEE Spoken Language Technology Workshop (SLT), pp. 448-455"
  doi: "10.1109/SLT.2018.8639699"
- title: "PIER: A Novel Metric for Evaluating What Matters in Code-Switching"
  authors: "Enes Yavuz Ugan, Ngoc-Quan Pham, Leonard Bärmann, Alex Waibel"
  year: 2025
  venue: "Proc. IEEE ICASSP 2025, pp. 1-5"
  doi: "10.1109/ICASSP49660.2025.10889660"
- title: "SEAME: a Mandarin-English Code-Switching Speech Corpus in South-East Asia"
  authors: "Dau-Cheng Lyu, Tien-Ping Tan, Eng Siong Chng, Haizhou Li"
  year: 2010
  venue: "Proc. Interspeech 2010, pp. 1986-1989"
  doi: "10.21437/Interspeech.2010-563"
- title: "Sinhala Speech Recognition for Interactive Voice Response Systems Accessed Through Mobile Phones"
  authors: "Wageesha Manamperi, Dinesha Karunathilake, Thilini Madhushani, Nimasha Galagedara, Dileeka Dias"
  year: 2018
  venue: "Proc. Moratuwa Engineering Research Conference (MERCon), pp. 241-246"
  doi: "10.1109/MERCon.2018.8421888"
- title: "Applicability of End-to-End Deep Neural Architecture to Sinhala Speech Recognition"
  authors: "Buddhi Gamage, Randil Pushpananda, Thilini Nadungodage, Ruvan Weerasinghe"
  year: 2024
  venue: "International Journal on Advances in ICT for Emerging Regions (ICTer), vol. 17, no. 1, pp. 17-21"
  doi: "10.4038/icter.v17i1.7273"
- title: "DPHuBERT: Joint Distillation and Pruning of Self-Supervised Speech Models"
  authors: "Yifan Peng, Yui Sudo, Shakeel Muhammad, Shinji Watanabe"
  year: 2023
  venue: "Proc. Interspeech 2023, pp. 62-66"
  doi: "10.21437/Interspeech.2023-1213"
- title: "Whisper-LM: Improving ASR Models with Language Models for Low-Resource Languages"
  authors: "Xabier de Zuazo, Eva Navas, Ibon Saratxaga, Inma Hernáez Rioja"
  year: 2025
  venue: "arXiv preprint"
  url: "https://arxiv.org/abs/2503.23542"
- title: "IndicSUPERB: A Speech Processing Universal Performance Benchmark for Indian Languages"
  authors: "Tahir Javed, Kaushal Bhogale, Abhigyan Raman, Pratyush Kumar, Anoop Kunchukuttan, Mitesh M. Khapra"
  year: 2023
  venue: "Proc. AAAI, vol. 37, no. 11, pp. 12942-12950"
  doi: "10.1609/aaai.v37i11.26521"
```

## Not verified
- I did not listen to any audio, so I cannot judge individual English-vs-loanword decisions beyond the two the paper itself flags.
- I could not inspect the TriLinSL or Lingalingeswaran models (not public); their training data and vocabularies are unverified.
- I did not re-run any model; every recomputation uses the released per-clip outputs.

## Recommendation: Major revision

The fixes are cheap: all are re-analyses of released outputs plus a short list of alternative spellings. But the code-switching conclusion in the abstract has to be rewritten before submission.

3-line summary:
1. The data and baseline work is valuable and mostly fair: contamination tables, CTC baselines given the same word model with α/β sensitivity under 1 point, beam checks for Whisper, released per-clip outputs.
2. The "lead is mostly spelling" claim rests on a whole-set, vowel-free skeleton metric. Split by clip, SPEAK-ASR has no code-switching deficit to explain, while ours keeps a real script-blind lead over the CTC models on English clips. Use a token-level transliteration metric with dual-spelling references, and fix the two rule-violating references.
3. Several Hugging Face years are wrong, three papers should cite their published versions, two baselines are no longer public, and the related work lacks prior Sinhala ASR (Manamperi 2018, Gamage 2024) and the code-switching metric precedents (Emond 2018, PIER).
