# Journal-Fit Review (Card #1): SCSE 2027 programme committee

Manuscript: "Sinhala Speech Recognition Beyond Read Speech: A Verified Noisy, Code-Switched Test Set and a Compact CTC Recogniser".
Reviewer role: senior PC member, speech and language technology. My focus is fit, claims, length and layout, and whether the paper is ready for blind review. Other seats cover the method and the statistics in depth.

What I checked:
- I read main.tex, abstract.tex, body.tex, results.tex, discussion.tex, conclusion.tex, notes.tex, every table in tables/, supplement.tex, refs.bib and LIMITATIONS.md.
- I extracted the text and metadata of main.pdf (11 pages) and supplement.pdf (5 pages), rendered pages 1-6 at 110 dpi, and zoomed in to 400 dpi on the Sinhala text.
- I copied the sources to the scratchpad, set `\appendixfalse` (the SCSE copy) and built that copy with tectonic. Nothing in paper/ was changed.
- I read the SCSE 2027 submission page (https://scse.kln.ac.lk/submissions). It says: 4-6 pages, A4, Times New Roman 10 pt, IEEE references, double-blind ("No author details should be available in the paper"), abstract of at most 300 words, at most 5 keywords, and at most 30% similarity excluding references.
- I web-searched two 2026 references, [2] (arXiv 2610.05681) and [37] (WorldSpeech, arXiv 2605.09167). Both exist with matching titles and authors.

## Overall view: significance, originality, fit

- **Fit: very good.** SCSE is an IEEE venue in Sri Lanka, and Sinhala ASR on real speech is squarely in scope. An audience there will care about code-switching and about cheap CPU and serverless deployment.
- **Originality: moderate, and it sits in the evaluation, not the model.** The new part is SiWild, the first public Sinhala test set I know of that combines real background noise, code-switching and a stated training-overlap audit, together with a comparison of 11 public systems that says what each one trained on. The recogniser is a careful but standard fine-tune of omniASR-CTC-300M with an n-gram word model. By the paper's own account it is not the most accurate system (SPEAK-ASR is 2.9 points better on SiWild), and its code-switching lead is "mostly a spelling convention".
- **Significance: real but limited by size.** SiWild is 82 clips (14.2 min) from seven videos, with one annotator who also built one of the compared systems. Two findings matter beyond this paper:
  - Rankings on SinhalaASR-Bench do not carry over to real speech. heymeowcat scores 3.6% on SA-B but 34.1% on SiWild, and Qwen3 and TriLinSL rank high on SA-B but low on SiWild.
  - Code-switching scores depend on the script convention used for English words.
  Both are worth publishing at SCSE. Neither is in the title or the contribution bullets.
- **Strengths a PC would value:**
  - Unusually candid reporting: what the evidence does and does not support, an explicit limitations list, and Holm correction with video-level resampling.
  - Every printed number comes from `tables/numbers.tex` through `\R{}`, so nothing is typed by hand.
  - Training overlap is flagged per cell in Table I.
  - The script-blind analysis argues against the authors' own headline.
  - The ethics and licence statement is thorough.
  - The layout is clean and the Sinhala script is shaped correctly.

The science is in reasonable shape for a short conference paper. The submission package is not. The SCSE copy does not compile cleanly, and the copy is not anonymised.

---

## CRITICAL

### C1. The SCSE copy (`\appendixfalse`) has 9 broken cross-references
- **Where:** body.tex l.37 and l.44; results.tex (SiWild paragraph, §VI-E and §VI-F); the captions of tables/curve.tex and tables/deploy.tex.
- **What I found:** I built main.tex with `\appendixfalse` in the scratchpad. The PDF is 6 pages and contains "??" nine times:
  - "Test sets (Table ?? in the appendix)": the words "in the appendix" are hard-coded, not wrapped in `\suppl`.
  - "Over all 200 paired comparisons we computed (Table ??)": `tab:holm`.
  - "p = 0.927; Table ??" and "The script-blind CER (Table ??)": `tab:cs`. The code-switching table exists only in the appendix, in both copies.
  - Table II caption: "the variants in Table ??" (`tab:fullcurve`).
  - Table IV caption: "Details: Tables ??, ??" (`tab:fullspeed`, `tab:fulllambda`).
  - "(Table ??)" twice in §VI-F (`tab:fulllambda`, `tab:segments`).
- **Why it matters:** this copy is the one that goes to SCSE. A paper with "??" in the text and captions looks unfinished, and two of the missing tables carry central evidence. `tab:cs` supports the abstract's last claim and §VI-E. `tab:fullsets` supports contribution 2, the overlap audit.
- **Fix:**
  - Route every appendix-only reference through a macro, e.g. `\newcommand{\apptab}[2]{\ifappendix Table~\ref{#1}\else #2\fi}`, with plain-text fallbacks such as "the supplement's table of test sets".
  - Move the two tables the argument depends on into the body (see M1).
  - Add a CI or Makefile step that builds both `\appendixtrue` and `\appendixfalse` and fails on "??" or on undefined-reference warnings.

### C2. The copy is not anonymised, but SCSE requires double-blind review
- **Where:** title block, `\hypersetup`, the Availability section, the appendix and the supplement.
- **What I found:** SCSE says "No author details should be available in the paper". Every leak a blind copy must remove:
  1. **Author block (p.1):** full name, "Independent Researcher", "Germany", e-mail address, ORCID. Replace it with "Anonymous Author(s)" and an empty affiliation.
  2. **PDF metadata:** the Author field reads "Shanaka A. Samarakoon", set by `\hypersetup{pdfauthor=...}` in main.tex l.18. Remove it, or set it to empty or "Anonymous", for the blind build. The creation date (2026-12-24) does not identify anyone. There is no XMP stream.
  3. **Availability section (p.5):** three URLs under the handle `shanaka95`: the HF dataset `shanaka95/SiWild`, GitHub `shanaka95/sinhala-stt` and HF models `shanaka95/sinhala-stt`. They appear as five link annotations in the PDF, so removing the visible text alone is not enough. Replace them with an anonymised mirror (for example anonymous.4open.science, or an anonymous HF organisation) or with "released upon acceptance".
  4. **"by e-mail to the author" and "through the repository's issue tracker"** (Availability): point to a person and a repository. Reword to "on request to the authors".
  5. **Singular "the author":** "The author, a native speaker, transcribed every clip" (§III) and "the author checked every number" (AI-use statement). Both reveal a single-author paper, and the first reveals that the author is the annotator. Use "a native-speaker annotator (one of the authors)" and "the authors".
  6. **"measured from a client in Germany"** in the Table XII caption (tables/full_lambda.tex). This is in the arXiv appendix and the supplement. Germany also appears in the author block. Use "from a client in Europe", or remove it in the blind build.
  7. **supplement.pdf title page** carries the author's name (supplement.tex l.15).
  8. **"the dataset card"** (the `\videos` macro in the SCSE copy): the only route to it is the author-named HF page. Point to an anonymised supplement instead.
  9. **The SiWild name and the title are searchable.** "SiWild Sinhala" finds the author-named HF dataset, and any arXiv posting before the decision finds the full author block. Host review artefacts anonymously, and check the SCSE preprint policy (see M5).
  10. **Self-references:** refs.bib has none, which is good. One unverified point: reference [23] is a Hub dataset under the account `anonymous-asr-review`. If it is the author's own, reviewers must not be able to tell that from the text. Describe it in the third person and keep the anonymous handle. I could not verify who owns it.
  11. **Hidden traces:** I found no file paths or user names in the extracted text or raw bytes of main.pdf or supplement.pdf. Re-check the blind build with `pdfinfo` and `strings`, because the streams are compressed.
- **Why it matters:** a non-blind copy is grounds for desk rejection.
- **Fix:** add `\newif\ifblind` to main.tex and supplement.tex. Gate the author block, `pdfauthor`, the URLs, "Germany" and the singular "author" on it. Build `main-blind.pdf` and grep its text and metadata for the handle, the surname, "Germany", "ORCID" and "gmail" before uploading.

---

## MAJOR

### M1. The SCSE copy is already exactly 6 full pages, yet the evidence for two contributions lives outside it
- **Where:** SCSE build pp.1-6; `\suppl` pointers throughout; tables/sets.tex and tables/cs.tex.
- **What I found:**
  - The `\appendixfalse` build fills page 6 to the bottom of both columns. There is no slack to fix C1 by adding tables.
  - Reviewers are sent to "the supplement" at least 8 times (WER, CIs, drafting bias, transcription consistency, Holm table, all noise conditions, Lambda, segments).
  - SCSE's page says nothing about supplementary material, and in this copy the supplement sits at an author-named GitHub address.
  - The code-switching table (`tab:cs`) is the only evidence for "Its lead on code-switched speech is mostly a spelling convention". The test-set and overlap table is the backbone of the "contamination-aware comparison". Neither is in the 6 pages.
  - A compact version of the overlap table already exists (tables/sets.tex, `tab:sets`) but is not input anywhere.
- **Why it matters:** an SCSE reader cannot check contributions 2 and 3 from the paper they are given.
- **Fix:**
  - Put tables/sets.tex and a cut-down tables/cs.tex in the body. Four systems × (no-EN CER, EN CER, script-blind, EN recall) is enough.
  - Free about 0.4 page:
    - Shorten §VI-F to the M3 CPU result plus one Lambda sentence, and cut Table IV to 4-6 rows. The Lambda thread-pinning detail and the 448-token remark can go to the supplement.
    - Merge the three Related-Work paragraphs.
    - Drop the 12-layer rows from Tables I and III, since the 12-layer model predates stage 2 and is not part of the story.
  - Upload the supplement through CMT if allowed, otherwise at an anonymised URL, and say in the text that it is anonymised.

### M2. The title and abstract claim more than the results show in two places
- **"Verified" (title, abstract, Conclusion "small verified test"):**
  - The references come from one annotator, who also built a compared system.
  - Pass 1 started from a SPEAK-ASR draft.
  - There is no agreement figure.
  - Notes (Appendix B) record digits in 9 clips, spelling variation within videos, two loanwords respelt as English, and two sung-English clips that should have been rejected.
  - "Two-pass" describes the process. "Verified" implies an independent check that did not happen.
  - Fix: "A Two-Pass Transcribed..." or simply "A Noisy, Partly Code-Switched Sinhala Test Set".
- **"Code-Switched Test Set" (title):**
  - Only 34 of 82 clips contain English, and 17 of those come from one career talk (§III, Table IX caption).
  - The bullets correctly say "partly code-switched". The title should match.
- **Abstract order:**
  - The abstract first states a lead on English-word clips (15.4 vs 29.9) and only at the end says the lead is "mostly a spelling convention".
  - A reader skimming the abstract takes away the lead. The retraction is the more robust finding.
  - Fix: put the two together, e.g. "...it leads the other CTC models on clips with English words, but script-blind scoring shows this is mostly because it writes English in Latin script, as the references do."
- **Optional, "compact":** at 316M the model is the same size as janiduchamika XLS-R and the base model. It is compact only relative to the Whisper models. Consider "an Efficient CTC Recogniser" or "a CPU-Ready CTC Recogniser", which the RTF results support.

### M3. Two contribution bullets go beyond the evidence
- **Bullet 3, "with each choice tested by paired bootstrap":**
  - The Sinhala-plus-Latin output layer, the LibriSpeech Latin data, the label-agreement filter on stage-2 clips and the stage-1 data mix are never ablated.
  - Table III tests fine-tuning, stage 2, the noise module, stage-2 data, the word model, int8 and depth.
  - Fix: "with fine-tuning, the noise module, stage-2 data, the word model and int8 each tested by paired bootstrap".
- **Bullet 1, "with the bias from machine drafts measured":**
  - Appendix B says only the detectable part (about 0.1 point) was measured, and that "anchoring shared by both passes ... needs a second annotator to rule out".
  - Fix: "with the detectable bias from machine drafts bounded".

### M4. Six index terms; SCSE allows at most five
- **Where:** `IEEEkeywords` in main.tex: Sinhala, speech recognition, code-switching, noise robustness, benchmark, low-resource.
- **Fix:** drop "low-resource" or "benchmark".

### M5. Preprint timing against SCSE's similarity limit and blind review
- **What I found:** SCSE caps similarity at 30% excluding references and says nothing about preprints. The plan includes an arXiv copy with the same body and the author's name.
- **Why it matters:** if it is posted before or during review:
  - the similarity check will match the submission almost entirely to the arXiv copy;
  - any reviewer who searches the title will find the author.
- **Fix:** ask the SCSE chairs about their arXiv policy before posting. If no policy, post the arXiv copy only after the decision, or declare it in CMT and give the arXiv copy a different title.

### M6. In one pass a reader cannot tell what is new and why it matters
- **Where:** §I bullets and closing paragraph; §VIII.
- **What I found:**
  - §I lists three artefacts (test set, comparison, recogniser) and then says "the results are mixed". It never states the findings that make the paper worth reading: SA-B rankings do not transfer, and script convention changes code-switching scores.
  - These appear only in Discussion (iii) and the last sentence of the Conclusion.
  - Results open with the recogniser against everyone else, which signals a model paper, but the model is not the most accurate.
  - The Conclusion is essentially one 100-word sentence with five clauses joined by "while" and "and". It is hard to read once.
- **Why it matters:** SCSE reviewers will skim. As written, they will judge it as a model paper that does not beat the Whisper baseline, not as an evaluation paper with an efficient open baseline.
- **Fix:**
  - Close §I with "Our main findings are: (1)... (2)... (3)..." in three short sentences:
    - SA-B rankings do not carry over to real noisy speech, and several baselines have trained on SA-B.
    - Code-switching scores depend on script convention, so a script-blind CER should be reported alongside CER.
    - An open int8 CTC model runs at RTF 0.06 on a laptop CPU and costs at least 9× less on Lambda, but is 2.9 points behind a Whisper-medium fine-tune.
  - Consider reordering the bullets so the comparison comes before the recogniser.
  - Rewrite §VIII as 3-4 short sentences that repeat those findings and the one next step.

---

## MINOR

1. **Claims that differ between sections.**
   - On bank, §I says janiduchamika+WM is "better". Results say p = 0.005, "not significant after Holm correction" (Holm p = 0.182, tables/full_holm.tex). §VIII says the baseline is "at least level". Pick one; "level (not significant after correction)" matches the data.
   - Discussion (ii) and §VIII say "lowest error in heavy babble". Results define heavy babble as 5 and 0 dB, but at 5 dB the gap to TriLinSL+WM is +0.6 [−0.4, +1.6], not significant. Say "lowest error in 0 dB babble".
2. **Seven or eight test sets.** The abstract and §I say seven test sets, but Results says "Table I gives CER on all eight sets", counting SA-B clean as a set. Say "on the seven sets (eight columns, with SA-B clean)".
3. **"Halves the base model's CER" (abstract, §VIII).** 23.6 → 11.7 combines fine-tuning and the word model, and the base model with the word model was never run. Add the greedy figure (23.6 → 12.6), or say "fine-tuning and the word model together halve...".
4. **Tables on p.4.**
   - Table I's caption is five lines of small capitals and hard to read. Move the dagger and double-dagger notes, the SA-B clean definition and the Qwen3-on-Omni note into a footnote line under the table.
   - Table II is wrapped in `\resizebox{\columnwidth}`, which shrinks it visibly below Table III's 8 pt. IEEE asks authors not to scale tables. Drop a column (e.g. SVAB clean, which repeats Table I) instead of scaling. The same applies to tables/videos.tex if it is used.
5. **Underfull line.** p.3, left column, the "Systems." paragraph ("Systems. The base model; omniASR-CTC-1B and") is stretched with very wide spaces (tectonic reports underfull hbox at body:43). Rephrase, or add `\hspace{0pt}` and a hyphenation point for "omniASR-CTC-1B".
6. **Sinhala script.**
   - At 400 dpi, "එකක් ගත්තා" (p.1), කාර් (p.2), ර/ය (p.3) and මැක්බුක් (p.4) are all correctly shaped, including the vowel signs and the al-lakuna (virama). Text extraction of මැක්බුක් gives a stray "˘", which is a ToUnicode issue, not a visual one.
   - `Scale=0.9` makes Sinhala look smaller and lighter than Times. Try 1.0.
   - Sinhala Sangam MN is an Apple system font, loaded from an absolute path (tectonic warns the build "may not be reproducible"), and its licence may not allow embedding. Switch to Noto Serif Sinhala (OFL) for reproducibility and IEEE PDF eXpress.
7. **Body font.** SCSE asks for Times New Roman 10 pt. TeX Gyre Termes is a Times clone at 10 pt and should be accepted, but run the PDF through IEEE PDF eXpress (if SCSE uses it) before the deadline. All fonts are embedded and there are no Type 3 fonts.
8. **References.**
   - [23] prints the author as "anonymous-asr review", having lost a hyphen. Brace it in refs.bib.
   - [43] bundles three models in one entry. IEEE style wants one entry each, and Table I cites them separately.
   - [5] breaks "https: //aclanthology..." after the colon. Drop the URL, since the ACL Anthology venue and pages are enough, or use `\url` with a no-break.
   - [11] "Seamless Communication, L. Barrault et al." mixes a team and a person. Use "L. Barrault et al. (Seamless Communication)".
   - [38] YODAS has no page numbers.
   - Hub models change over time: give a commit or revision hash for every Hub model and dataset ([21]-[24], [32]-[35], [41]-[46]), as [46] already does with "revision 2".
9. **"(the appendix)" / "(the supplement)" as bare parentheticals** (§III twice; §VI-A) reads oddly. Use "(Appendix B)" or "(see the supplement)".
10. **Seven videos or nine.** §III and the bullets say seven YouTube videos. The Table XV caption adds that two more videos (17 candidates) gave no usable clip, so 130 candidates came from nine videos. Say this in §III.
11. **Pointers to the appendix in the arXiv copy.** "Table IX" (§VI-A, §VI-E) is in the appendix but the text does not say so, unlike "Table XV in the appendix". Make them consistent. Otherwise the arXiv body plus appendix split works well: the body is self-contained on 6 pages, the appendix repeats the supplement with full tables, and Appendix B carries the transcript-quality notes.
12. **Upload date.** The news programme was uploaded on 21 December 2026, a few days before the PDF was built (24 December). That is fine, but reviewers may ask whether the clip choice was fixed before the systems were scored on it. Add one clause on when the clip list was frozen.

---

## Recommendation

**Major revision.** Most of the problems are in the submission package, not the science: broken references in the SCSE build, no anonymisation, too many keywords, and key tables outside the 6 pages. Add a few claims to tighten ("verified", "code-switched", "each choice tested", "bias measured") and an introduction that states the findings. The evaluation work is careful and honest, and the paper fits SCSE well. After these fixes I would expect it to be acceptable.

**3-line summary:**
1. Good SCSE fit. The new part is the SiWild test set, the overlap-aware comparison and its two findings (SA-B rankings don't carry over; script convention drives code-switching scores), not the recogniser.
2. Not ready to submit: the `\appendixfalse` build has 9 "??" references, and the copy carries the author's name, e-mail, ORCID, PDF metadata, `shanaka95` URLs, "Germany" and the singular "the author".
3. Tighten the title and bullets ("verified", "code-switched", "each choice tested"), cut to 5 keywords, move the overlap and code-switching tables into the 6 pages by trimming deployment detail, and state the findings in §I.
