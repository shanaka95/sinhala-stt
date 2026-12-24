# Layout re-review (round 2)

Sources: the page images `rereview/pages/main_p01–p11.png` and `supp_p01–p04.png`, plus `main.log` and `supplement.log` (same build, 24 Dec 15:09), `rereview/main.txt` and the `tables/*.tex` sources. pymupdf was not installed, so I judged font sizes from the table source.

## Verdict

**Minor fixes.** The page limit holds: body and references end on page 6, and Appendix A starts at the top of page 7. Neither log has an overfull box. Both must-fix items are fixed. Still open: the `TRANSCRIBE.PY` caption bug, a near-empty page 11, a half-empty page 7, and one sentence on p3 that ends in a semicolon.

## First-round items

| # | Sev. (R1) | Item | Status | Page(s) | Note |
|---|---|---|---|---|---|
| 1 | must-fix | Table VIII scaled to ~15 pt | **Fixed** | main p8, supp p4 (S8) | Now `\footnotesize` at natural width. |
| 2 | must-fix | Supp Lambda table past right margin | **Fixed** | supp p4 (S9) | No overfull in `supplement.log`; the table sits inside the frame. |
| 3 | should-fix | Table VII s.d. at 5 pt | **Fixed** | main p8, supp p2 (S3) | The whole table is `\scriptsize` (7 pt), so the s.d. matches the values. See new item N4 (cramped columns). |
| 4 | should-fix | Appendix start page nearly empty | **Fixed** (heading) / see N2 | main p7 | Table V now sits under the heading. The lower ~45% of the page is still blank. |
| 5 | should-fix | `transcribe.py` set as TRANSCRIBE.PY | **Not fixed** | main p9 (Table X), supp p3 (S7) | The new `\tpyname` macro still uses plain `\texttt`, so the caption's small caps still win. |
| 6 | should-fix | Supplement numbering I–X | **Fixed** | supp p1–p4 | S1–S10, in order. |
| 7 | should-fix | ASCII hyphens in intervals | **Fixed** | main p8, supp p2 | Intervals are now in math mode; `main.txt` has no `[-`. |
| 8 | should-fix | Table V "best per column" wording | **Fixed** | main p7, supp p1 | Now reads "Best CER per column in bold". |
| 9 | should-fix | Table II N0/M0/B5/B0 undefined | **Fixed** | main p4 | The caption defines them. |
| 10 | should-fix | Reference word gaps | **Fixed** | main p6 | The bibliography is ragged-right and `xurl` is loaded. Small underfull boxes remain at [32] and [43] but are not visible. See N3 for the URL breaks. |
| 11 | should-fix | "https:" / "//…" break in Availability | **Fixed** | main p5 | All three URLs sit on their own lines, with normal spacing. |
| 12 | should-fix | Table XIII justified gaps, number format | **Partly** | main p10, supp p2 (S4) | The numbers now read 7,473 / 9,292. The cells are still justified ("real   noise,   vlogs/news,   code-", badness 10000) and "com-mands" is still hyphenated. Use `>{\raggedright\arraybackslash}p{…}`. |
| 13 | nit | p4 left column: two floats, three text lines | Not fixed | main p4 | Acceptable. |
| 14 | should-fix | Long small-caps captions | **Not fixed** | main p4 (Table I, 5 lines), p10 (Table XI, 8 lines), supp p4 (S9) | Move the definitions into a `\footnotesize` table note. |
| 15 | nit | Gappy "Systems.  The  base  model;" line | Not fixed | main p3 left | Still badness 10000 (log line 897). |
| 16 | nit | Name breaks at internal hyphens | Not fixed | p1 ("LF-/MMI", "OpenSLR-/52"), p2 ("SPEAK-/ASR"), p3 ("Qwen3-/ASR"), p5 ("omniASR-CTC-/300M") | `\mbox{}` the short names. |
| 17 | nit | "12 − 24 layers" | **Partly** | p8 Table VI fixed ("12 layers − 24 layers"); p4 Table III still "12 − 24 layers" | |
| 18 | nit | "LM" vs "WM" | Not fixed | main p10 (XIII), p11 (XIV), supp S4/S5 | "Min." and "SPEAK" are still undefined in the Table XIV caption. |
| 19 | nit | SA-Bench / Code-sw. / Omnilingual vs SA-B / CS / Omni | Not fixed | main p9 (Table IX) vs p4 | |
| 20 | nit | 116 vs 118 English words | **Partly** | p2 vs p7, p8 | Table VIII's caption now explains the gap ("only words of two or more Latin letters"). Table V's caption and the body ("118 tokens") still do not. |
| 21 | nit | [5] "[Online]. Available:"; "Librispeech" | Not fixed | main p6, [5] and [36] | |
| 22 | nit | Italic vs upright "MacBook" | Not fixed | p1 italic, p4 upright | |
| 23 | nit | Sinhala size | No change; renders correctly | p1, p2, p4 | No tofu. Conjuncts are correct in මැක්බුක්, එකක් ගත්තා and කාර්. |
| 24 | nit | Float page centring; supplement title page | **Partly** | supp p1 fixed (S1 now starts on p1). Main p11: Table XIV still sits alone, vertically centred. | See N2. |
| 25 | should-fix | Body points to supplement, not appendix | **Fixed** | p3, p5 | The body now cites the appendix tables. The supplement appears only in the release list. |

## Checklist

- Body and references end on page 6: **yes**. The last body text is the top two lines of p6, and [51] ends in the right column of p6.
- Nothing from the body spills onto page 7: **yes**. p7 opens with "Appendix A / Full results".
- No near-empty page: **no**. Main p11 holds only Table XIV, and roughly 70% of the page is blank. Main p7 is about 45% blank. See N2.
- Fonts consistent: yes (Termes, LM Mono for code and IDs, Sinhala Sangam MN).
- No text or table running into the margins or the other column: yes. Neither log has an overfull box, and visually every table sits inside the frame.
- No table scaled to an odd font size: yes. Tables use `\footnotesize`, and Tables VII and S3 use `\scriptsize`.
- Table captions readable: mostly yes. Table XI / S9 (8 lines of small caps) and Table I (5 lines) are hard going.
- Table numbering in order: yes, I–XIV in the main paper and S1–S10 in the supplement.
- Reference list: no large word gaps. URLs break mid-token without a marker (N3).
- Sinhala renders with no boxes or tofu: yes.
- Orphan headings at a column bottom: none. Single-word widows: none seen.

## New problems

| # | Page | Problem | Fix |
|---|---|---|---|
| N1 | main p3, left col | The "Systems." paragraph ends with a semicolon: "…identically for all GPU systems (only Omni has such clips);" and the next paragraph starts "Metrics." (`body.tex` line 42). | Change the final `;` to `.` |
| N2 | main p7, p9, p11 | Float pages waste space. p7 is half blank under Table V. p9 has a large gap between Tables IX and X because the float page is spread vertically. p11 holds only Table XIV, vertically centred. | In the appendix preamble, set `\setlength{\@fptop}{0pt}`, `\setlength{\@fpsep}{12pt}` and `\setlength{\@fpbot}{0pt plus 1fil}` (inside `\makeatletter`) so float pages fill from the top. Also raise `\topfraction` to .95 and `\setcounter{topnumber}{3}` (and `\dbltopfraction` / `dbltopnumber` if the appendix stays two-column) so Table VI can join Table V on p7. With the shorter Table XI caption (item 14), Table XIV should then fit on p10 and the appendix should end one page earlier. |
| N3 | main p6, refs [22], [23], [30], [32], [44], [46] | `xurl` breaks URLs anywhere with no marker: "exp-1 / 0-medium-all" ([32]) reads as "exp-1", and there are also "kensho-techn / ologies", "…-185 / k" and "hu / ggingface". | Optional: restrict breaks to `/`, `-` and `_` (`\def\UrlBreaks{\do\/\do\-\do\_}` after loading `url` instead of `xurl`), or accept as is (common in IEEE proceedings). |
| N4 | main p8 (Table VII), supp p2 (S3) | `\tabcolsep` is 1.5 pt, so neighbouring "value±s.d." cells nearly touch ("11.9±0.3 32.1±1.0"). The SNR groups are hard to tell apart. | Raise `\tabcolsep` to 2–2.5 pt if it still fits, or add `@{\hspace{4pt}}` between the Noise, Music and Babble groups. |
| N5 | main p9 (Table X), supp p3 (S7) | Same as item 5: `\tpyname` is defined as `\texttt{transcribe.py}`, which still picks up LMMonoCaps in the caption. | `\DeclareRobustCommand{\tpyname}{\textnormal{\ttfamily transcribe.py}}` (or `{\upshape\ttfamily transcribe.py}`) in both `main.tex` and `supplement.tex`. |

## Notes

- `main.log` has 9 underfull boxes: the p3 "Systems." line, references [32] and [43], and Table XIII cells. `supplement.log` has 5, all in the Table S4 cells. Neither log has an overfull box.
- Supplement p1 now carries Table S1, so no supplement page is near-empty. The supplement title block still has no affiliation or date (nit).
- Nothing on pages 1–6 needs to move to meet the page limit. Fixes N2 and 14 only affect the appendix and do not touch the body's page count.
