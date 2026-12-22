## Main results: CER % (WER %)

SiWild clips: 82 (second-pass references)

| System | SiWild (real noise) | Bank (clean) | Code-switched |
|---|---|---|---|
| SPEAK-ASR Whisper-medium | 8.8 (22.2) | 6.0 (26.0) | 21.9 (33.5) |
| SPEAK-ASR Whisper-medium, beam 5 | 8.9 (22.8) | 5.9 (25.7) | 24.0 (34.0) |
| Ours int8 CPU + word model | 11.6 (28.3) | 4.3 (17.5) | 8.6 (18.7) |
| Ours + word model | 11.7 (28.5) | 4.3 (17.2) | 8.8 (18.7) |
| Ours (greedy) | 12.6 (38.2) | 7.6 (34.0) | 11.3 (34.4) |
| Ours int8 CPU (greedy) | 12.7 (38.0) | 7.5 (33.9) | 12.4 (34.0) |
| Ours before noise training (teacher24) | 15.5 (48.5) | 9.9 (47.1) | 14.4 (44.5) |
| Ours 12-layer int8 CPU | 16.4 (48.6) | 10.1 (45.0) | 14.9 (44.7) |
| Ours 12-layer int8 + word model | 16.8 (36.0) | 6.3 (22.5) | 13.2 (25.8) |
| janiduchamika XLS-R + our word model | 18.5 (38.7) | 3.2 (15.9) | 41.3 (50.6) |
| Qwen3-ASR-0.6B Sinhala (MLX 8-bit) | 18.8 (41.0) | 6.7 (25.9) | 11.2 (25.1) |
| TriLinSL w2v-BERT 2.0 + our word model | 19.6 (43.3) | 3.7 (19.0) | 39.4 (55.5) |
| omniASR-CTC-1B | 19.8 (49.9) | 8.9 (42.5) | 41.0 (64.6) |
| TriLinSL w2v-BERT 2.0 | 20.7 (54.6) | 6.0 (31.1) | 39.7 (58.5) |
| janiduchamika XLS-R | 20.8 (51.9) | 6.0 (29.1) | 42.6 (54.1) |
| kasunw Whisper-large-v3, beam 5 | 21.5 (52.0) | 7.2 (34.9) | 28.0 (43.8) |
| omniASR-LLM-300M | 22.9 (47.3) | 6.5 (33.9) | 43.9 (60.7) |
| kasunw Whisper-large-v3 | 23.3 (54.1) | 7.4 (35.1) | 28.5 (45.4) |
| Base: omniASR-CTC-300M | 23.6 (61.7) | 11.1 (52.6) | 37.8 (60.4) |
| SinhaSpeech Whisper-small | 25.3 (53.5) | 6.6 (23.0) | 37.7 (48.9) |
| heymeowcat Whisper-small | 34.1 (56.5) | 6.9 (25.2) | 41.7 (52.9) |
| Lingalingeswaran Whisper-small | 49.5 (77.8) | 11.2 (48.4) | 36.9 (63.2) |

Script-blind CER % (consonant skeleton: an English word in Sinhala letters counts as right, so systems are not penalised for the spelling convention):

| System | siwild | bank | svab |
|---|---|---|---|
| SPEAK-ASR Whisper-medium | 6.6 | 3.9 | 4.6 |
| SPEAK-ASR Whisper-medium, beam 5 | 6.8 | 3.8 | 3.6 |
| Ours int8 CPU + word model | 8.0 | 1.8 | 5.5 |
| Ours + word model | 7.9 | 1.8 | 6.5 |
| Ours (greedy) | 8.0 | 3.9 | 7.4 |
| Ours int8 CPU (greedy) | 7.9 | 3.8 | 7.8 |
| Ours before noise training (teacher24) | 10.6 | 5.4 | 8.6 |
| Ours 12-layer int8 CPU | 11.2 | 7.1 | 9.3 |
| Ours 12-layer int8 + word model | 12.6 | 4.3 | 10.1 |
| janiduchamika XLS-R + our word model | 8.6 | 1.7 | 8.6 |
| Qwen3-ASR-0.6B Sinhala (MLX 8-bit) | 11.0 | 3.7 | 6.4 |
| TriLinSL w2v-BERT 2.0 + our word model | 9.1 | 1.7 | 12.4 |
| omniASR-CTC-1B | 9.2 | 3.8 | 12.0 |
| TriLinSL w2v-BERT 2.0 | 8.5 | 2.9 | 10.9 |
| janiduchamika XLS-R | 10.0 | 3.3 | 8.4 |
| kasunw Whisper-large-v3, beam 5 | 9.9 | 3.7 | 3.7 |
| omniASR-LLM-300M | 11.6 | 2.8 | 9.3 |
| kasunw Whisper-large-v3 | 11.4 | 3.6 | 4.5 |
| Base: omniASR-CTC-300M | 11.7 | 5.5 | 6.5 |
| SinhaSpeech Whisper-small | 10.7 | 4.3 | 11.8 |
| heymeowcat Whisper-small | 24.7 | 4.7 | 9.3 |
| Lingalingeswaran Whisper-small | 30.9 | 6.2 | 10.4 |

## Paired bootstrap, CER(other) - CER(ours + word model), 95% CI, p

| System | siwild | bank | svab |
|---|---|---|---|
| Ours (greedy) | +0.9 [+0.2, +1.6] p=0.0168 | +3.3 [+2.7, +4.1] p=0.0001 | +2.5 [+1.0, +4.1] p=0.0001 |
| Ours int8 CPU + word model | -0.1 [-0.5, +0.4] p=0.763 | +0.0 [-0.2, +0.2] p=0.979 | -0.2 [-1.1, +0.7] p=0.696 |
| Ours int8 CPU (greedy) | +1.0 [+0.3, +1.8] p=0.0098 | +3.2 [+2.5, +3.9] p=0.0001 | +3.6 [+2.1, +5.2] p=0.0001 |
| Ours before noise training (teacher24) | +3.8 [+2.6, +5.0] p=0.0001 | +5.7 [+4.6, +6.7] p=0.0001 | +5.6 [+3.4, +7.8] p=0.0001 |
| Ours 12-layer int8 CPU | +4.7 [+3.6, +5.9] p=0.0001 | +5.8 [+4.6, +7.0] p=0.0001 | +6.1 [+3.8, +8.4] p=0.0001 |
| Ours 12-layer int8 + word model | +5.1 [+3.4, +6.9] p=0.0001 | +2.0 [+0.8, +3.2] p=0.0004 | +4.4 [+1.5, +7.2] p=0.0036 |
| Base: omniASR-CTC-300M | +11.9 [+9.4, +14.5] p=0.0001 | +6.8 [+5.4, +8.5] p=0.0001 | +29.0 [+24.0, +34.0] p=0.0001 |
| omniASR-CTC-1B | +8.1 [+5.9, +10.6] p=0.0001 | +4.6 [+3.0, +6.5] p=0.0001 | +32.1 [+26.1, +38.4] p=0.0001 |
| omniASR-LLM-300M | +11.2 [+7.8, +16.1] p=0.0001 | +2.3 [+1.2, +3.3] p=0.0001 | +35.1 [+28.5, +41.9] p=0.0001 |
| SPEAK-ASR Whisper-medium | -2.9 [-4.9, -1.1] p=0.001 | +1.8 [+0.8, +2.7] p=0.0004 | +13.1 [+9.2, +17.3] p=0.0001 |
| SPEAK-ASR Whisper-medium, beam 5 | -2.8 [-4.7, -1.1] p=0.0008 | +1.6 [+0.7, +2.6] p=0.0014 | +15.2 [+10.9, +19.5] p=0.0001 |
| kasunw Whisper-large-v3 | +11.6 [+9.1, +14.1] p=0.0001 | +3.1 [+2.1, +4.1] p=0.0001 | +19.7 [+13.3, +26.1] p=0.0001 |
| kasunw Whisper-large-v3, beam 5 | +9.8 [+7.5, +12.1] p=0.0001 | +3.0 [+2.0, +3.9] p=0.0001 | +19.2 [+13.4, +25.0] p=0.0001 |
| TriLinSL w2v-BERT 2.0 | +9.0 [+6.7, +11.3] p=0.0001 | +1.8 [+0.8, +2.7] p=0.001 | +30.9 [+25.6, +36.3] p=0.0001 |
| TriLinSL w2v-BERT 2.0 + our word model | +7.9 [+5.4, +10.5] p=0.0001 | -0.6 [-1.5, +0.3] p=0.209 | +30.5 [+25.4, +35.7] p=0.0001 |
| janiduchamika XLS-R | +9.1 [+6.8, +11.5] p=0.0001 | +1.8 [+0.8, +2.6] p=0.0004 | +33.8 [+26.9, +41.0] p=0.0001 |
| janiduchamika XLS-R + our word model | +6.8 [+4.4, +9.3] p=0.0001 | -1.0 [-1.9, -0.3] p=0.0048 | +32.5 [+25.5, +39.7] p=0.0001 |
| SinhaSpeech Whisper-small | +13.6 [+4.0, +31.7] p=0.0001 | +2.3 [+1.3, +3.3] p=0.0001 | +28.9 [+22.8, +35.2] p=0.0001 |
| heymeowcat Whisper-small | +22.4 [+18.6, +26.5] p=0.0001 | +2.6 [+0.9, +4.5] p=0.0016 | +32.9 [+26.0, +39.9] p=0.0001 |
| Lingalingeswaran Whisper-small | +37.8 [+30.7, +45.8] p=0.0001 | +6.9 [+5.7, +8.2] p=0.0001 | +28.1 [+22.4, +33.9] p=0.0001 |
| Qwen3-ASR-0.6B Sinhala (MLX 8-bit) | +7.1 [+4.2, +10.5] p=0.0001 | +2.4 [+1.5, +3.4] p=0.0001 | +2.4 [-0.5, +5.2] p=0.108 |

fine-tuned vs base (greedy): siwild -10.9 [-13.6, -8.4] p=0.0001; bank -3.5 [-5.2, -2.1] p=0.0001; svab -26.5 [-31.2, -21.8] p=0.0001

noise training (t2) vs before (teacher24): siwild -2.9 [-4.0, -1.7] p=0.0001; bank -2.3 [-3.1, -1.5] p=0.0001; svab -3.1 [-4.5, -1.7] p=0.0001

word model: siwild -0.9 [-1.6, -0.2] p=0.0168; bank -3.3 [-4.1, -2.7] p=0.0001; svab -2.5 [-4.1, -1.0] p=0.0001

int8 CPU vs fp16 GPU: siwild +0.1 [-0.2, +0.5] p=0.586; bank -0.1 [-0.3, +0.0] p=0.174; svab +1.1 [+0.2, +2.1] p=0.018

int8 CPU vs fp16 GPU, with word model: siwild -0.1 [-0.5, +0.4] p=0.763; bank +0.0 [-0.2, +0.2] p=0.979; svab -0.2 [-1.1, +0.7] p=0.696

12 layers vs 24 layers (int8, greedy): siwild +3.7 [+2.5, +4.9] p=0.0001; bank +2.6 [+1.7, +3.5] p=0.0001; svab +2.5 [+0.6, +4.5] p=0.0146

SPEAK-ASR beam 5 vs greedy: siwild +0.0 [-0.4, +0.4] p=0.958; bank -0.1 [-0.4, +0.1] p=0.219; svab +2.0 [-0.1, +4.6] p=0.0852

kasunw beam 5 vs greedy: siwild -1.8 [-2.7, -1.0] p=0.0001; bank -0.1 [-0.4, +0.1] p=0.441; svab -0.5 [-3.6, +2.7] p=0.767

Video-level bootstrap on SiWild (resampling the 7 videos): speak -2.9 [-5.5, -1.2] p=0.0014; ft -10.9 [-18.2, -5.2] p=0.0006; stage2 -2.9 [-3.7, -1.9] p=0.0012; lm -0.9 [-1.9, +0.3] p=0.121; qwen +7.1 [+4.4, +9.7] p=0.0006; janidu +6.8 [+1.1, +14.9] p=0.0002

## SiWild per video, CER %

| Video | clips | Ours + word model | Ours (greedy) | SPEAK-ASR Whisper-medium | janiduchamika XLS-R + our word model | Base: omniASR-CTC-300M |
|---|---|---|---|---|---|---|
| -d9z76I6THI | 13 | 10.6 | 12.4 | 12.5 | 14.8 | 28.4 |
| 1lDUfJzR1Fg | 15 | 18.4 | 17.6 | 15.1 | 25.0 | 28.5 |
| 7-W6OEWwie0 | 17 | 8.3 | 10.4 | 7.1 | 9.4 | 15.8 |
| CuM9s0HUQpI | 1 | 95.2 | 100.0 | 0.0 | 119.0 | 100.0 |
| Jm2v8CZAuqQ | 17 | 12.8 | 12.4 | 9.9 | 33.6 | 35.2 |
| Y9wLKbgyP8A | 2 | 35.6 | 35.6 | 6.3 | 44.4 | 31.2 |
| kbQncWnWuQQ | 17 | 6.9 | 8.7 | 3.5 | 6.9 | 12.9 |

Leave-one-video-out, ours+LM minus SPEAK-ASR (CER points): -d9z76I6THI: +3.5, 1lDUfJzR1Fg: +2.8, 7-W6OEWwie0: +3.4, CuM9s0HUQpI: +2.7, Jm2v8CZAuqQ: +2.9, Y9wLKbgyP8A: +2.3, kbQncWnWuQQ: +2.7

## Word-model weights (alpha, beta): CER % at the shipped 0.5/0.5 and at each model's best grid point (16 points)

| Model | siwild shipped / best (at) | bank shipped / best (at) | svab shipped / best (at) |
|---|---|---|---|
| Ours + word model | 11.7 / 11.0 (a0.3b2) | 4.3 / 4.2 (a0.7b1) | 8.8 / 8.8 (a0.5b2) |
| TriLinSL w2v-BERT 2.0 + our word model | 19.6 / 18.6 (a0.3b2) | 3.7 / 3.6 (a0.5b1) | 39.4 / 38.0 (a0.3b2) |
| janiduchamika XLS-R + our word model | 18.5 / 18.3 (a0.5b1) | 3.2 / 3.2 (a0.5b0.5) | 41.3 / 41.1 (a0.7b0) |

## Held-out noise (bank): CER %, mean ± sd over 3 independent noise draws

| System | clean | noise 20dB | noise 10dB | noise 5dB | noise 0dB | music 20dB | music 10dB | music 5dB | music 0dB | babble 20dB | babble 10dB | babble 5dB | babble 0dB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ours + word model | 4.3 | 4.6±0.3 | 5.5±0.3 | 6.7±0.2 | 10.4±0.6 | 4.7±0.1 | 5.5±0.3 | 7.2±0.4 | 14.1±1.0 | 4.9±0.1 | 7.1±0.1 | 11.9±0.3 | 32.1±1.0 |
| Ours (greedy) | 7.6 | 8.1±0.2 | 9.5±0.3 | 11.3±0.3 | 14.6±0.3 | 8.1±0.2 | 9.8±0.5 | 11.6±0.7 | 18.5±0.9 | 8.4±0.1 | 11.5±0.3 | 16.8±0.2 | 36.1±1.2 |
| Ours before noise training (teacher24) | 9.9 | 11.0±0.4 | 13.3±0.4 | 16.5±0.2 | 22.8±1.3 | 11.4±0.1 | 14.3±0.4 | 18.8±0.4 | 32.3±2.0 | 12.1±0.3 | 20.3±0.5 | 38.1±2.0 | 72.1±2.4 |
| SPEAK-ASR Whisper-medium | 6.0 | 6.7±0.2 | 8.8±0.3 | 10.7±0.7 | 15.4±0.4 | 7.0±0.2 | 8.5±0.1 | 10.9±0.6 | 18.5±0.5 | 8.0±0.7 | 13.1±0.5 | 23.2±1.0 | 53.2±1.3 |
| janiduchamika XLS-R + our word model | 3.2 | 4.0±0.3 | 5.5±0.2 | 7.5±0.4 | 12.4±0.6 | 4.4±0.1 | 5.7±0.2 | 8.6±0.2 | 19.4±1.7 | 4.4±0.2 | 7.8±0.6 | 17.2±0.7 | 47.7±1.4 |
| janiduchamika XLS-R | 6.0 | 7.0±0.2 | 8.9±0.3 | 11.3±0.3 | 16.4±0.5 | 7.4±0.2 | 9.3±0.3 | 12.2±0.5 | 23.7±1.4 | 7.6±0.1 | 12.2±0.5 | 22.5±1.0 | 54.1±1.3 |
| TriLinSL w2v-BERT 2.0 + our word model | 3.7 | 3.8±0.1 | 4.5±0.1 | 5.6±0.1 | 8.7±0.3 | 3.9±0.2 | 4.7±0.1 | 6.0±0.3 | 12.4±0.6 | 4.2±0.0 | 6.7±0.4 | 12.5±0.2 | 38.0±0.2 |
| Base: omniASR-CTC-300M | 11.1 | 13.3±0.8 | 15.6±1.1 | 19.4±0.9 | 29.2±1.0 | 13.4±0.2 | 16.5±0.3 | 21.6±1.1 | 39.6±4.2 | 14.6±0.9 | 21.9±0.6 | 40.3±0.8 | 79.2±2.1 |

## Held-out noise (svab): CER %, mean ± sd over 3 independent noise draws

| System | clean | noise 20dB | noise 10dB | noise 5dB | noise 0dB | music 20dB | music 10dB | music 5dB | music 0dB | babble 20dB | babble 10dB | babble 5dB | babble 0dB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ours + word model | 8.8 | 8.8±0.3 | 10.9±0.6 | 14.3±1.5 | 19.1±2.4 | 8.9±0.1 | 10.2±0.7 | 14.1±1.6 | 22.1±1.4 | 8.9±0.4 | 11.7±0.2 | 19.5±2.2 | 43.3±2.0 |
| Ours (greedy) | 11.3 | 12.3±0.2 | 13.4±0.2 | 16.7±1.2 | 21.9±2.1 | 12.0±0.3 | 13.5±0.7 | 17.6±1.0 | 26.0±1.9 | 12.6±0.1 | 14.7±0.2 | 22.5±1.6 | 43.1±1.3 |
| Ours before noise training (teacher24) | 14.4 | 15.0±0.5 | 17.0±0.3 | 22.7±1.2 | 29.5±2.7 | 15.3±0.2 | 17.1±0.7 | 23.2±1.5 | 36.0±1.2 | 15.6±0.3 | 21.4±0.5 | 34.9±2.2 | 61.2±1.7 |
| SPEAK-ASR Whisper-medium | 21.9 | 21.0±0.7 | 22.3±1.7 | 24.3±2.5 | 31.3±3.0 | 20.5±1.1 | 21.3±0.3 | 22.3±1.5 | 29.5±0.7 | 23.2±0.9 | 23.7±1.4 | 33.7±1.3 | 56.6±1.2 |
| janiduchamika XLS-R + our word model | 41.3 | 41.3±0.2 | 42.7±0.2 | 45.2±0.8 | 49.1±1.9 | 41.3±0.2 | 43.0±0.8 | 46.4±0.7 | 53.4±1.2 | 41.4±0.2 | 44.3±0.3 | 50.9±0.4 | 64.1±0.6 |
| janiduchamika XLS-R | 42.6 | 42.9±0.2 | 44.3±0.5 | 47.7±1.5 | 51.5±1.3 | 43.1±0.4 | 45.0±0.7 | 48.8±0.4 | 55.6±0.8 | 43.3±0.4 | 47.2±0.6 | 53.9±1.1 | 68.6±0.9 |
| TriLinSL w2v-BERT 2.0 + our word model | 39.4 | 39.5±0.3 | 41.1±0.8 | 44.0±0.2 | 47.0±1.4 | 39.4±0.4 | 41.2±0.4 | 43.5±0.9 | 48.4±0.5 | 39.9±0.4 | 42.5±0.4 | 49.2±1.3 | 64.7±1.3 |
| Base: omniASR-CTC-300M | 37.8 | 37.8±0.4 | 39.4±0.6 | 43.4±1.7 | 50.0±2.2 | 38.2±0.1 | 40.3±0.7 | 44.9±0.9 | 54.8±2.5 | 38.3±0.6 | 42.2±0.8 | 50.1±1.2 | 73.0±0.5 |

## Reference change between first and second pass: CER % against each

| System | first pass | second pass |
|---|---|---|
| Ours + word model | 11.7 | 11.7 |
| Ours (greedy) | 12.6 | 12.6 |
| Ours int8 CPU + word model | 11.7 | 11.6 |
| Ours int8 CPU (greedy) | 12.7 | 12.7 |
| Ours before noise training (teacher24) | 15.5 | 15.5 |
| Ours 12-layer int8 CPU | 16.4 | 16.4 |
| Ours 12-layer int8 + word model | 16.8 | 16.8 |
| Base: omniASR-CTC-300M | 23.6 | 23.6 |
| omniASR-CTC-1B | 19.9 | 19.8 |
| omniASR-LLM-300M | 22.8 | 22.9 |
| SPEAK-ASR Whisper-medium | 8.7 | 8.8 |
| SPEAK-ASR Whisper-medium, beam 5 | 8.7 | 8.9 |
| kasunw Whisper-large-v3 | 23.2 | 23.3 |
| kasunw Whisper-large-v3, beam 5 | 21.4 | 21.5 |
| TriLinSL w2v-BERT 2.0 | 20.5 | 20.7 |
| TriLinSL w2v-BERT 2.0 + our word model | 19.5 | 19.6 |
| janiduchamika XLS-R | 20.7 | 20.8 |
| janiduchamika XLS-R + our word model | 18.4 | 18.5 |
| SinhaSpeech Whisper-small | 25.2 | 25.3 |
| heymeowcat Whisper-small | 34.1 | 34.1 |
| Lingalingeswaran Whisper-small | 49.4 | 49.5 |
| Qwen3-ASR-0.6B Sinhala (MLX 8-bit) | 18.8 | 18.8 |

Clips whose transcript changed in the second pass: 6 of 82; letters changed: 0.2% of the first-pass text

Determinism: rerun of ours (GPU, greedy) gave identical text on 82/82 clips.

## Public test splits: CER % (WER %); n = sabench 9292, sabench_clean 7810, yt 405, yt_noisy 15, cs 62, omni 111

| System | sabench | sabench_clean | yt | yt_noisy | cs | omni |
|---|---|---|---|---|---|---|
| Ours (greedy) | 6.6 (32.3) | 6.6 (32.4) | 13.2 (37.8) | 17.8 (43.5) | 4.3 (16.9) | 8.5 (28.2) |
| Qwen3-ASR-0.6B Sinhala (MLX 8-bit) | 4.6 (20.8) | 4.7 (21.2) | 16.2 (33.8) | 18.5 (41.9) | 10.0 (16.8) | 35.0 (55.7) |
| Ours before noise training (teacher24) | 8.9 (40.8) | 9.0 (40.7) | 17.7 (49.8) | 21.7 (57.3) | 7.2 (24.3) | 10.6 (37.3) |
| janiduchamika XLS-R | 6.5 (23.7) | 7.2 (24.1) | 30.3 (60.0) | 31.1 (67.3) | 65.5 (69.9) | 12.9 (46.9) |
| TriLinSL w2v-BERT 2.0 | 5.3 (27.2) | 5.4 (27.3) | 30.7 (63.6) | 31.0 (69.8) | 61.7 (66.1) | 12.4 (48.7) |
| Base: omniASR-CTC-300M | 75.8 (92.9) | 79.2 (94.9) | 34.4 (68.3) | 41.4 (80.2) | 58.5 (68.8) | 12.6 (48.4) |
| Qwen3-ASR-0.6B Sinhala, 28 s chunks | - | - | - | - | - | 13.0 (34.7) |

## English words kept in Latin script: recall % of reference English words

| System | siwild (n words) | svab (n words) | yt (n words) | cs (n words) |
|---|---|---|---|---|
| Ours + word model | 50 | 75 | - | - |
| Ours (greedy) | 40 | 57 | 60 | 79 |
| Ours int8 CPU + word model | 50 | 77 | - | - |
| Ours int8 CPU (greedy) | 39 | 58 | - | - |
| Ours before noise training (teacher24) | 27 | 48 | 46 | 70 |
| Ours 12-layer int8 CPU | 21 | 36 | - | - |
| Ours 12-layer int8 + word model | 34 | 71 | - | - |
| Base: omniASR-CTC-300M | 4 | 7 | 1 | 8 |
| omniASR-CTC-1B | 4 | 1 | - | - |
| omniASR-LLM-300M | 0 | 2 | - | - |
| SPEAK-ASR Whisper-medium | 74 | 46 | - | - |
| SPEAK-ASR Whisper-medium, beam 5 | 74 | 42 | - | - |
| kasunw Whisper-large-v3 | 3 | 36 | - | - |
| kasunw Whisper-large-v3, beam 5 | 3 | 37 | - | - |
| TriLinSL w2v-BERT 2.0 | 0 | 0 | 0 | 2 |
| TriLinSL w2v-BERT 2.0 + our word model | 1 | 0 | - | - |
| janiduchamika XLS-R | 0 | 0 | 0 | 0 |
| janiduchamika XLS-R + our word model | 0 | 0 | - | - |
| SinhaSpeech Whisper-small | 29 | 5 | - | - |
| heymeowcat Whisper-small | 0 | 4 | - | - |
| Lingalingeswaran Whisper-small | 3 | 27 | - | - |
| Qwen3-ASR-0.6B Sinhala (MLX 8-bit) | 49 | 77 | 66 | 82 |

Reference English words per set: siwild 116, svab 132, yt 801, cs 525
