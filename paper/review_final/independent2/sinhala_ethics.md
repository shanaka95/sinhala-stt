# Independent review: Sinhala data quality, transcription conventions, ethics

Reviewer angle: computational linguist (Sinhala script, colloquial and literary Sinhala, code-switching) and dataset ethics.
Material read: `paper/*.tex` (main, abstract, body, results, discussion, conclusion), `paper/tables/numbers.tex`, `release/siwild/README.md`, `release/siwild/siwild.jsonl` (all 130 rows, **all 82 test references read**), `release/siwild/siwild_latin_tokens.tsv`, `eval/norm.py`, `eval/analyze.py`, `eval/ytnoisy/manifest.jsonl` + `adjudicated.json`, per-clip outputs in `eval/results/results_siwild.json` and `results_lm_siwild.json`, `lm_words.txt`.
I did not listen to any audio. I edited no paper or data file. My scripts are in the scratchpad (`impact.py`, `oov.py`). My CER code reproduces the paper's numbers (ours 11.70, SPEAK-ASR 8.84), so the figures below are on the same footing.

## Verdict

**Not ready for arXiv as it stands, but it can be fixed in a day.** The colloquial-as-spoken rule is mostly followed well. Two of the 82 test clips are not Sinhala speech at all: one is a Christmas carol and one is "Happy Birthday" being sung. Both references were copied from the SPEAK-ASR draft, so they reward the system that drafted them. The dataset card's counts are out of date. The "script-blind CER" is described as a lower bound, which it is not. It also strips vowels and every ර/ය from purely Sinhala words. The ethics section is accurate as far as it goes, but it leaves several things out. The headline ranking does not change: SPEAK-ASR stays ahead on SiWild.

Counts asked for: **34 clips with English, 48 without, 118 Latin tokens and 1,690 words, recounted and confirmed** in the data, the paper and the TSV, which match each other exactly. The card's table (32 clips, 115 tokens, 1,691 words) is out of date.

---

## Findings

### B1. Clip Y9wLKbgyP8A_00924 is a Christmas carol with a wrong reference (blocking)
- Evidence: the reference is `receiver king letter every odd prepare room i have not nature sing`. The SPEAK-ASR draft is the same apart from one word (`recovery` became `prepare`). omniASR-CTC-1B outputs `receive her king let every heart prepare himro and evenan nature sing`. That is "Joy to the World": *"Let earth receive her King; let every heart prepare Him room, and heaven and nature sing"*. The clip has the lowest `level_range_db` in the set (6.5 dB). The same video lost 10 of its 12 candidates to "music". So this clip is music over speech, which the paper says was rejected, and its reference is a Whisper hallucination of the lyrics that was accepted in pass 1 and confirmed in pass 2.
- Effect: SPEAK-ASR makes 6 edits in 66 letters on this clip, ours 57 and kasunw 62. omniASR-1B, which heard the lyrics more correctly, is charged 23. The clip adds 11 Latin tokens to the "English" counts.
- Fix: reject the clip, or at least move it out of the test set. Re-run the tables.

### B2. Clip CuM9s0HUQpI_00272 is singing ("happy birthday to you."), accepted unchanged from the draft (blocking, together with B1)
- Evidence: in pass 1 the reference was accepted as drafted, full stop included. It is the only clip kept from a video whose other 15 candidates were all rejected for music. It is group singing, not Sinhala speech, and probably happens at a party where children may be present (see E3).
- Effect of B1 and B2 together. Without them: ours 11.70 → 11.04 and SPEAK-ASR 8.84 → 8.86, so the gap shrinks from 2.9 to 2.2 points. On the English split: ours 15.37 → 13.88 and SPEAK-ASR 12.92 → 13.04, so the two are nearly level. On the CTC baselines: janiduchamika+LM 18.45 → 17.78 and omni-1B 19.85 → 19.59. Removing them also changes "seven videos" to six, "65 CC clips from six videos" to 64 from five, and the English counts to 32 clips and 102 tokens.
- These two clips are also evidence of pass-1 anchoring, which the pass-2 check cannot detect: pass 2 confirmed both.
- Fix: drop both clips. Re-run `analyze.py`/`make_tables.py`. Update the abstract, Section 3, the card, and the sentence saying pass 2 "rejected none".

### S1. Dataset card counts disagree with the data and the paper (should fix)
- `README.md` table: "32 (115 English word tokens)" and "1,691 words". The Conventions section of the same card says 118 tokens and its Limitations section says 34 clips. The data, `numbers.tex` and the TSV all give **34 clips, 118 tokens, 1,690 words**.
- The card's pass-2 line ("75 confirmed, 7 corrected ... leaving 6 changed") does not match the stored `pass2_status` (76 correct, 6 fixed). It can be explained by the revert, but should be written as final counts.
- Fix: generate the card's numbers from `summary.json`, as is already done for the paper.

### S2. Pass 2 flipped loanwords from Sinhala to Latin script, against the stated rule; this flip is the entire measured "draft bias" (should fix)
- `1lDUfJzR1Fg_00247`: pass 1 `ඉස්පයිසි` became `spicy` in pass 2. The prothetic **ඉ-** (*ispaisi*) is the textbook sign of a loanword said the Sinhala way, which the paper's rule says stays in Sinhala script.
- `1lDUfJzR1Fg_00384`: pass 1 `ටේස්ට්` became `taste` in pass 2. Of the systems, only ours wrote this word in Latin (`test`).
- Effect: scoring with the pass-1 spelling of just these two words gives SPEAK-ASR 8.75 instead of 8.84 and leaves ours unchanged. The paper's "detectable drafting bias is about a tenth of a point" (8.7 → 8.8) is therefore a script convention change made after seeing the systems' outputs, not a correction of what was heard.
- Fix: revert the two flips, or justify them by re-listening. Rewrite §6.6 (`sec:draftbias`) to say what the pass-2 changes were.

### S3. Many reference spellings and script choices are inherited from the SPEAK-ASR draft (should fix: disclose, ideally re-check)
- Of the 1,561 Sinhala-script reference tokens, 20 are not in the 500k-word LM vocabulary. **16 of those 20 appear verbatim in the SPEAK-ASR draft**; 1 appears in our output. Several are misspellings kept from the draft: `සාමන්‍යයෙන්` (for සාමාන්‍යයෙන්, Jm2v8CZAuqQ_01812), `නෙදරලන්තය` (kbQncWnWuQQ_00270; the same clip elsewhere has `නෙදර්ලන්තය` with hal kirima), `ගනත්වයක්` (kbQncWnWuQQ_00209, against `ඝනත්වය` in _00229), `සදහා` (kbQncWnWuQQ_00451, against `සඳහා` in _00473/_00503), `කිලෝමිටර්` (_00229, against `කිලෝමීටර්` in _00090), `අහඬත්` (Jm2v8CZAuqQ_01219), `ඉඩකඩංවලට` (7-W6OEWwie0_02719).
- Script choices match the draft where they contradict nearby choices:
  - `-d9z76I6THI_00923` has `taxi driver` in Latin, but `-d9z76I6THI_01182` from the same speaker and video has `ඩ්‍රයිවර්` in Sinhala script. That is the draft's spelling, and our output (`driver`) is charged for it.
  - `Jm2v8CZAuqQ_01995` has `science specially සයන්ස් career`, the same word in both scripts in one breath, exactly as in the draft.
  - `1lDUfJzR1Fg_01395` has `ලයික් කරනවට, කමෙන්ට් කරනවට, subscribe කරනවට`, as in the draft.
- Other examples where English plurals appear in Sinhala script: `රුම්ස් වලට` (rooms) next to Latin `contacts`, `citations`, `bottles`, `settings`. Also `ෆුට්කෝට්`, `ගයිස්`, `ලැප්ටොප්`, `බ්ලොග්`, `ඇපල් කෙයා` (Sinhala script) beside `restaurant`, `pool table`, `green label` (Latin), all in one vlog.
- Each choice may be right for the audio; I cannot hear it. Still, "decided word by word" with one annotator who saw a draft gives a convention that cannot be verified, and it tilts towards the drafting system. Since the code-switching result is "mostly a spelling convention", this matters.
- Fix: disclose in §3 and the card that pass-1 spellings and script choices were anchored on the draft. Better: do a draft-free spelling pass (standard orthography, ණ/න and ළ/ල, hal kirima, ඳ/ද), or have a second annotator label only the script of each English or loanword token, and report agreement.

### S4. "Numbers are written as spoken" is not followed (should fix)
- Digits appear in 9 clips: `ඩොලර් 5500ක්` (1lDUfJzR1Fg_00494), `square 1 ... level 4 ... entrance 4` (_00848, apparently said in English), `අක්කර 372 දෙක` (7-W6OEWwie0_01949, which says "two" twice; the draft had `37 දෙක`, so this is probably a mistake), `1980` (_02114), `අක්කර 25 ක්` (_02225), `2021` (kbQncWnWuQQ_00209, _00422), `103` (_00393), `58100` (_00422), `1800` (_00533).
- The same narrator in the same video has number words elsewhere: `හතළිස් එක්දහස් පන්සීය විසිහයක්` (_00090), `යුරෝ බිලියන හැට පහක්` (_00371) and `මිලියන් දාහතයි දශම දෙකයි අටක්` (_00209), but `ඩොලර් බිලියන 103 ක්` (_00393). The suffix is attached in `5500ක්` but separate in `25 ක්`, `103 ක්` and `1800 ත්`.
- Both CER and the skeleton metric keep digits as digits, so a system that writes the spoken words is charged fully (see S6).
- Fix: write all numbers as spoken words (Sinhala or English words, as said), or change the stated rule and normalise numbers in scoring.

### S5. Orthographic and segmentation inconsistency inside the same video (should fix or neutralise in the normaliser)
- Same video, different spelling: `බරපතල` (7-W6OEWwie0_01071) and `බරපතළ` (_02552); `යුද හමුදා` and `යුදහමුදා` **in one clip** (_00523); `ඒවගේම` and `ඒ වගේම` (kbQncWnWuQQ, several clips); `පුරවැසිභාවය` (_00451) and `පුරවැසි භාවය` (_00503); `උදාරණයක්` (Jm2v8CZAuqQ_00532) and `උදාහරණයක්` (_01171); `තත්වෙකට` and `තත්ත්වයකට`.
- ණ/න and ළ/ල are spelling-only distinctions in modern Sinhala, but the references mix them: `තිබුනු` and `තිබුණා`, `උනා`/`උනේ`/`හම්බුනේ` alongside `වුණා`/`වුණේ`, `කලේ`/`කලා` (standard කළ-).
- Likely misspellings that are not colloquial forms: `ජම්මාන්තර` (for ජන්මාන්තර, 7-W6OEWwie0_01290), `නිලදාරින්ට` (නිලධාරීන්ට, _00523), `ස්තුතී` (×2).
- Postpositions are sometimes split off (`හැනෝයි වලට`, `කෑම වල`, `රුපියල් වලින්`, `පැරිස් වල`) and sometimes joined (`ගම්වල`, `මිලවල්`, `ඉඩකඩංවලට`). This is the main reason WER is unreliable here, which the paper already accepts, but the spaces are also counted in CER.
- Fix: either correct the references to one orthography, or add a documented Sinhala normalisation step (ණ→න, ළ→ල, optionally ඝ→ග and ධ→ද), and report CER both with and without it.

### S6. The "script-blind CER" (consonant skeleton) is not a lower bound and is wrong for Sinhala in several ways (should fix)
Implementation: `eval/norm.py: skel()` (an identical copy is in `eval/checks/norm.py`). I tested it directly; the English side used a stub of cmudict, because cmudict is not installed here.
1. **It runs on every word, not only English ones.** All vowels, both independent and dependent signs, are dropped from Sinhala words too, and Sinhala grammar is carried largely in vowels. With the code as written: `එනවා` (come) = `යනවා` (go) = `ඉන්නවා` (stay) = `nv`; `කරනවා` (do) = `කනවා` (eat) = `knv`; `අපි` (we) = `අපේ` (our) = `p`; `ගියා` = `ගියේ` = `g`; `එයාට` = `ඔයාට` = `t`. In the SiWild references, 21 different word types map to `n` (`යන්නේ, එන්න, ඕන, ඉන්න, උනා ...`) and 9 types map to the empty string (`ඒ, අර, ඔය, ඔයා, එය, යුරෝ, ආයෙ, අය, ඇරියේ`); that is 44 tokens that can be dropped for free.
2. **`replace("r","").replace("y","")` also deletes Sinhala ර and ය** (`රට` = `ට`; `ඔයා` = ``). It is meant to handle non-rhotic English and Sinhala yansaya, but it removes real Sinhala consonants.
3. **Repeated characters are collapsed after joining the words and after digits are added**: `skel("100") == skel("10")` and `skel("5500") == "50"`, and runs merge across word boundaries.
4. **Prenasalised consonants are treated inconsistently.** `ඹ`→`b` but `ම්බ`→`mb`, and `ඬ`→`d` but `න්ඩ`→`nd`. So `කොළඹ`/`කොළම්බ` and `අහඬත්`/`අහන්ඩත්` (the same sound, both common in casual writing and in ASR output) count as errors. Meanwhile `ඳ`/`ද` (a real contrast) are merged. The function splits a non-contrast and merges a real one. Separately, `ඹ` is listed under both b and m, and `setdefault` silently keeps b.
5. **Digits are kept as digits**, so the digit-versus-words problem in S4 still counts as hearing error.
6. **The denominator is the skeleton length**, about 40% of the reference letters (4,055 of 10,249). The percentage is therefore not on the CER scale. "Lower bound on hearing errors" (results.tex, `sec:cs`) cannot be claimed: vowel errors are hidden, but spelling-variant errors (points 3–5) are added, and the rate is divided by a smaller number.
- What this does to the paper: the conclusion that "SPEAK-ASR is ahead even script-blind" is probably still true. But the metric does not measure what its name says, and on the 48 Sinhala-only clips it is just a vowel-blind CER.
- Fix (smallest): call it an "approximate consonant-skeleton CER", drop "lower bound", and state that it removes vowels and ර/ය everywhere. Better fix: make only the Latin tokens script-blind. Transliterate Latin words in the reference and hypothesis to Sinhala script with one fixed G2P (CMU to Sinhala), or map Sinhala-script hypothesis words aligned to English reference spans. Leave Sinhala words unchanged and compute ordinary CER. Also fix the digit collapse (apply the `(.)\1+` regex only to letters and before joining), and map ඹ/ඬ/ඳ/ඟ consistently with their clusters.

### S7. A partial word at the clip edge appears to be kept, against the rule (should fix after re-listening)
- `1lDUfJzR1Fg_01395` starts with `top එක මං ඕන් කරලා`. In a video about buying a laptop this is almost certainly "(lap)top" cut at the clip start, and the draft also had `top`. The card says a word cut by the clip edge is dropped. `kbQncWnWuQQ_00229` starts with `හතළිස් එකක්` (the end of a number) and several clips start with a bare `තියනවා.`. These may be whole words, but they are worth checking.
- Fix: re-listen to the first and last word of every clip.

### Minor
- M1. "English words" in fact counts Latin-script tokens: proper nouns (`vietnam`, `halong`, `canadian`), acronyms (`isis`, `cctv`, `h`) and the 11 carol-hallucination tokens. Call them "Latin-script tokens" in the card and the paper, or exclude names.
- M2. Proper nouns are split across scripts: `vietnam`/`halong bay`/`new york` in Latin, but `හැනෝයි`, `මිසිසාගා`, `පැරිස්`, `රොටර්ඩැම්` in Sinhala. Fine if that is how they were said, but the rule should mention names.
- M3. `has_english` is derived from `[A-Za-z]` in the text (`build_release.py:32`). That is consistent, but it inherits B1/B2.
- M4. `7-W6OEWwie0_02114` shows that pass-1 anchoring is real: the draft's `1880` survived pass 1 and was fixed only in pass 2. This is a good example to cite in the limitations.

---

## Ethics

### E1. Transcripts of the standard-licence news programme are released under CC BY 4.0 (should fix)
- The card says "Transcripts and metadata: CC BY 4.0" with no exception. The 17 transcripts of `7-W6OEWwie0` (Mee Massoo TV, standard YouTube licence) reproduce copyrighted speech, so the author cannot grant CC BY over them. Short excerpts for research are probably defensible (in Germany, §51 or §60d UrhG; elsewhere, fair use), but that is a different claim from a CC BY grant.
- Fix: exclude those 17 transcripts from the CC BY grant and state the basis (research quotation / TDM exception), or release only their IDs and times.

### E2. Third-party music in "CC BY" audio (should fix)
- The CC BY mark on YouTube covers only what the uploader owns. Clip B1 is a recording of a carol (the lyrics and melody are public domain, but the recording may not be), and many vlog clips carry background music. The card says each clip "keeps its video's licence". Add a sentence saying that background music belongs to third parties and is not covered, and remove B1 in any case.

### E3. No statement about minors (should fix)
- There is no statement anywhere. The party-vlog clip (B2, a birthday party) and the vlogs (e.g. `ළමයින්ට` in -d9z76I6THI_00848) could contain children's voices. Fix: check, then add "no clip contains an identifiable child's voice to our knowledge", or remove such clips.

### E4. Sensitive content and personal data about identifiable people (should fix)
- The 17 news clips discuss allegations that a named army colonel supplied weapons to Zahran's group (the Easter-attack context, `7-W6OEWwie0_00799`), name a minister (`අරුණ ජයසේකර`, _01016), and cover Sinhala–Muslim tension, Muslim burial grounds and a disputed Buddhist site (Arisimale). Unproven criminal allegations about identifiable people count as sensitive data under GDPR Art. 10, and the author is in Germany. The paper states its own limit on speech ("only speech its creators published") but not this.
- Fix: add a content note to the card, give the legal basis in one sentence (GDPR Art. 6(1)(f) and Art. 89 research processing of public broadcasts), and consider whether the news video is needed. It is the only source of the "after every baseline" freshness argument, so keeping it with a note is reasonable.

### E5. Removal route (should fix)
- The only route is a public GitHub issue. That forces a speaker to identify themselves in public and to have a GitHub account, which is a poor fit for an erasure request under GDPR Art. 17. Fix: add a private email address. Say that removal also covers the HF dataset files and later versions, and give a time frame (e.g. 30 days).
- Note that the clip removal would not reach copies already downloaded; worth one sentence.

### E6. Podcast training audio (should fix: transparency)
- The paper is honest that standard-licence videos were used "for training only, without their creators' opt-in" and that the weights are research-only. Missing:
  - the legal basis: the EU/German TDM exception (§44b UrhG) requires checking for a machine-readable opt-out, and §60d covers non-commercial scientific research;
  - the fact that downloading conflicts with the YouTube Terms of Service;
  - whether the 46 videos or their channels are listed anywhere (I found no list), and whether creators can ask to have them excluded from future models.
- Fix: one sentence on the legal basis and opt-out handling, plus a list of channels or video IDs in the repository (or a reason for not listing them).

### E7. Other missing items for an arXiv data paper (minor)
- There is no statement that no ethics board reviewed the work (fine for an independent researcher, but it should be said).
- The annotator is the author, which is disclosed; no payment or consent issue.
- The "real speech" claim depends on no source being text-to-speech. `kbQncWnWuQQ` ("IAM lanka", 17 clips, 21% of the set) is scripted literary narration of the kind Sinhala "facts" channels often produce with TTS. Confirm it is a human voice, by listening or from the channel.

---

## What I could not check
- **No audio listening.** Every script-choice, partial-word and colloquial-form judgement above comes from reading the text, comparing it with the drafts and the system outputs, and checking consistency within each video. B1 is identified from the lyrics that several systems output, not by ear, but the evidence is strong.
- Live YouTube licence status of the six CC BY videos, and whether the uploaders own the content. No network access was used.
- Whether children appear in the clips (E3), and whether `kbQncWnWuQQ` is TTS (E7).
- Whether the GitHub issue tracker in the removal route exists and is public.
- The list of 46 podcast videos, and whether any SiWild video overlaps the training audio. The training indices (`experiments/server_b/data/*.jsonl`) have no video-ID field, so my grep for the SiWild IDs there proves nothing.
- The English side of `skel()` was tested with a small stub of cmudict (the real module is not installed), so I did not recompute the paper's script-blind numbers. The Sinhala-side findings in S6 do not depend on cmudict.
- Unrelated to this angle: `key.pem` and `cert.pem` sit in the project root. I did not open them. Check that they are not in the public GitHub repository.
