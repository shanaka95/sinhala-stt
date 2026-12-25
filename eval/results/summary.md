## Main results: CER % (WER %)

SiWild clips: 82 (second-pass references)

| System | SiWild (real noise) | Bank (clean) | Code-switched |
|---|---|---|---|
| SPEAK-ASR Whisper-medium | 8.8 (22.2) | 6.0 (26.0) | 21.9 (33.5) |
| SPEAK-ASR Whisper-medium, beam 5 | 8.9 (22.8) | 5.9 (25.7) | 24.0 (34.0) |
| Ours int8 CPU + word model | 11.4 (27.9) | 4.3 (17.7) | 8.6 (18.5) |
| Ours + word model | 11.7 (28.5) | 4.3 (17.2) | 8.8 (18.7) |
| Ours (greedy) | 12.6 (38.2) | 7.6 (34.0) | 11.3 (34.4) |
| Ours int8 CPU (greedy) | 12.7 (37.8) | 7.5 (34.2) | 12.4 (33.7) |
| Ours before noise training (teacher24) | 15.5 (48.5) | 9.9 (47.1) | 14.4 (44.5) |
| Ours 12-layer int8 CPU | 16.4 (48.6) | 10.1 (45.0) | 14.9 (44.7) |
| Ours 12-layer int8 + word model | 16.6 (35.7) | 6.4 (22.5) | 12.9 (25.3) |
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
| Ours int8 CPU + word model | 7.8 | 1.9 | 5.5 |
| Ours + word model | 7.9 | 1.8 | 6.5 |
| Ours (greedy) | 8.0 | 3.9 | 7.4 |
| Ours int8 CPU (greedy) | 7.8 | 3.9 | 7.8 |
| Ours before noise training (teacher24) | 10.6 | 5.4 | 8.6 |
| Ours 12-layer int8 CPU | 11.2 | 7.1 | 9.3 |
| Ours 12-layer int8 + word model | 12.7 | 4.5 | 9.6 |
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
| Ours int8 CPU + word model | -0.3 [-0.7, +0.1] p=0.181 | +0.0 [-0.2, +0.2] p=0.891 | -0.2 [-1.2, +0.6] p=0.623 |
| Ours int8 CPU (greedy) | +1.0 [+0.3, +1.8] p=0.0116 | +3.3 [+2.6, +4.0] p=0.0001 | +3.6 [+2.1, +5.2] p=0.0001 |
| Ours before noise training (teacher24) | +3.8 [+2.6, +5.0] p=0.0001 | +5.7 [+4.6, +6.7] p=0.0001 | +5.6 [+3.4, +7.8] p=0.0001 |
| Ours 12-layer int8 CPU | +4.7 [+3.6, +5.9] p=0.0001 | +5.8 [+4.6, +7.0] p=0.0001 | +6.1 [+3.8, +8.4] p=0.0001 |
| Ours 12-layer int8 + word model | +4.9 [+3.2, +6.7] p=0.0001 | +2.1 [+0.9, +3.3] p=0.0002 | +4.1 [+1.2, +6.8] p=0.006 |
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

real-noise module: t2 vs same stage 2 without it (greedy): siwild +0.3 [-0.4, +1.0] p=0.382; bank +0.5 [+0.0, +1.0] p=0.052; svab -0.3 [-2.1, +1.4] p=0.777

stage-2 data without real noise vs stage 1 (greedy): siwild -3.2 [-4.3, -2.0] p=0.0001; bank -2.8 [-3.6, -2.0] p=0.0001; svab -2.8 [-4.5, -0.9] p=0.0032

word model: siwild -0.9 [-1.6, -0.2] p=0.0168; bank -3.3 [-4.1, -2.7] p=0.0001; svab -2.5 [-4.1, -1.0] p=0.0001

int8 CPU vs fp16 GPU: siwild +0.1 [-0.2, +0.5] p=0.616; bank -0.1 [-0.3, +0.1] p=0.534; svab +1.1 [+0.2, +2.1] p=0.0182

int8 CPU vs fp16 GPU, with word model: siwild -0.3 [-0.7, +0.1] p=0.181; bank +0.0 [-0.2, +0.2] p=0.891; svab -0.2 [-1.2, +0.6] p=0.623

12 layers vs 24 layers (int8, greedy): siwild +3.7 [+2.5, +4.9] p=0.0001; bank +2.5 [+1.6, +3.4] p=0.0001; svab +2.5 [+0.6, +4.5] p=0.0144

SPEAK-ASR beam 5 vs greedy: siwild +0.0 [-0.4, +0.4] p=0.958; bank -0.1 [-0.4, +0.1] p=0.219; svab +2.0 [-0.1, +4.6] p=0.0852

kasunw beam 5 vs greedy: siwild -1.8 [-2.7, -1.0] p=0.0001; bank -0.1 [-0.4, +0.1] p=0.441; svab -0.5 [-3.6, +2.7] p=0.767

Video-level bootstrap on SiWild (resampling the 7 videos): speak -2.9 [-5.5, -1.2] p=0.0014; ft -10.9 [-18.2, -5.2] p=0.0006; stage2 -2.9 [-3.7, -1.9] p=0.0012; realnoise +0.3 [-0.5, +1.0] p=0.408; lm -0.9 [-1.9, +0.3] p=0.121; qwen +7.1 [+4.4, +9.7] p=0.0006; janidu +6.8 [+1.1, +14.9] p=0.0002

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

## Training-seed spread (t2 recipe), CER %

| Run | siwild | bank | svab | greedy, then + word model |
|---|---|---|---|---|
| seed 0 (released) | 12.6 / 11.7 | 7.6 / 4.3 | 11.3 / 8.8 | |
| seed 1 | 12.6 / 11.5 | 7.1 / 3.9 | 11.5 / 9.3 | |
| seed 2 | 12.5 / 11.8 | 7.2 / 3.7 | 11.1 / 8.3 | |
| mean ± sd | 12.6 ± 0.0 / 11.6 ± 0.1 | 7.3 ± 0.3 / 4.0 ± 0.3 | 11.3 ± 0.2 / 8.8 ± 0.5 | |
| own-nonoise | 12.3 / 11.0 | 7.1 / 4.4 | 11.6 / 8.6 | |
| own-teacher24 | 15.5 | 9.9 | 14.4 | |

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
| own-seed1 | 7.1 | 7.8±0.3 | 9.2±0.1 | 10.9±0.3 | 14.9±0.4 | 7.9±0.1 | 9.7±0.3 | 11.6±0.2 | 18.0±0.5 | 8.0±0.1 | 11.0±0.1 | 16.6±0.2 | 36.7±0.6 |
| own-seed2 | 7.2 | 7.8±0.2 | 8.9±0.1 | 10.8±0.3 | 14.6±0.4 | 8.0±0.0 | 9.3±0.7 | 11.7±0.5 | 18.2±1.3 | 8.2±0.1 | 10.9±0.1 | 16.8±0.0 | 37.0±0.5 |
| own-nonoise | 7.1 | 7.7±0.1 | 9.2±0.0 | 11.5±0.3 | 16.8±0.9 | 7.9±0.2 | 9.9±0.3 | 13.1±0.8 | 25.2±2.3 | 8.2±0.3 | 13.6±0.0 | 27.4±2.0 | 63.4±2.6 |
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
| own-seed1 | 11.5 | 12.2±0.2 | 13.9±0.5 | 17.5±1.1 | 22.2±2.3 | 11.9±0.2 | 13.2±0.6 | 17.6±1.0 | 25.4±0.9 | 12.5±0.2 | 14.9±0.4 | 22.6±1.2 | 43.8±1.2 |
| own-seed2 | 11.1 | 11.5±0.3 | 13.0±0.6 | 15.7±1.3 | 21.2±2.5 | 11.3±0.2 | 12.5±0.6 | 16.6±1.1 | 25.9±2.0 | 11.9±0.5 | 14.5±0.5 | 22.3±1.6 | 43.0±1.0 |
| own-nonoise | 11.6 | 12.4±0.4 | 14.1±0.5 | 18.4±1.2 | 24.3±2.1 | 12.6±0.1 | 13.9±0.6 | 18.7±1.7 | 30.7±2.2 | 12.9±0.3 | 17.1±0.1 | 29.8±2.8 | 56.3±0.9 |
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
| Ours int8 CPU + word model | 11.4 | 11.4 |
| Ours int8 CPU (greedy) | 12.7 | 12.7 |
| Ours before noise training (teacher24) | 15.5 | 15.5 |
| Ours 12-layer int8 CPU | 16.4 | 16.4 |
| Ours 12-layer int8 + word model | 16.6 | 16.6 |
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

Segment length (CER %): 2s 18.9/18.5/19.2; 2s+LM 17.6/15.5/14.5; 3s 16.0/14.1/15.8; 3s+LM 14.1/10.5/10.7; 5s 14.6/9.0/12.4; 5s+LM 12.3/5.6/8.6; 8s 13.5/7.7/12.4; 8s+LM 11.4/4.4/8.6; 20s 12.7/7.5/12.4; 20s+LM 11.4/4.3/8.6

## Public test splits: CER % (WER %); n = sabench 9292, sabench_clean 7810, yt 405, yt_noisy 15, cs 62, omni 111

| System | sabench | sabench_clean | yt | yt_noisy | cs | omni |
|---|---|---|---|---|---|---|
| SinhaSpeech Whisper-small | 5.6 (20.8) | 6.4 (22.1) | 5.8 (15.9) | 2.8 (11.7) | 52.8 (56.5) | 15.9 (33.9) |
| Ours + word model | 4.4 (22.3) | 4.6 (23.1) | 11.9 (29.4) | 15.7 (33.1) | 3.2 (10.2) | 9.6 (24.5) |
| SPEAK-ASR Whisper-medium | 2.6 (12.2) | 2.7 (12.6) | 12.5 (23.7) | 15.7 (28.2) | 21.1 (28.8) | 15.5 (36.9) |
| Ours (greedy) | 6.6 (32.3) | 6.6 (32.4) | 13.2 (37.8) | 17.8 (43.5) | 4.3 (16.9) | 8.5 (28.2) |
| Qwen3-ASR-0.6B Sinhala (MLX 8-bit) | 4.6 (20.8) | 4.7 (21.2) | 16.2 (33.8) | 18.5 (41.9) | 10.0 (16.8) | 35.0 (55.7) |
| Ours 12-layer int8 CPU | 8.1 (37.2) | 8.2 (37.1) | 16.7 (48.1) | 21.1 (59.7) | 8.7 (30.9) | 11.1 (37.8) |
| Ours before noise training (teacher24) | 8.9 (40.8) | 9.0 (40.7) | 17.7 (49.8) | 21.7 (57.3) | 7.2 (24.3) | 10.6 (37.3) |
| janiduchamika XLS-R + our word model | 5.8 (20.7) | 6.6 (22.1) | 28.7 (50.8) | 28.1 (55.6) | 65.3 (66.7) | 11.4 (35.5) |
| omniASR-CTC-1B | 48.9 (71.9) | 52.3 (74.3) | 29.4 (57.7) | 35.1 (65.7) | 54.1 (61.4) | 9.2 (36.2) |
| TriLinSL w2v-BERT 2.0 + our word model | 4.0 (20.9) | 4.2 (21.7) | 30.1 (54.6) | 31.0 (58.1) | 61.3 (62.1) | 12.2 (37.4) |
| janiduchamika XLS-R | 6.5 (23.7) | 7.2 (24.1) | 30.3 (60.0) | 31.1 (67.3) | 65.5 (69.9) | 12.9 (46.9) |
| TriLinSL w2v-BERT 2.0 | 5.3 (27.2) | 5.4 (27.3) | 30.7 (63.6) | 31.0 (69.8) | 61.7 (66.1) | 12.4 (48.7) |
| omniASR-LLM-300M | 15.4 (50.2) | 16.3 (51.7) | 31.3 (55.8) | 33.1 (62.9) | 67.3 (66.9) | 8.9 (28.1) |
| kasunw Whisper-large-v3 | 6.7 (30.7) | 6.7 (30.9) | 33.2 (61.9) | 32.9 (64.9) | 55.0 (56.8) | 21.0 (52.5) |
| Base: omniASR-CTC-300M | 75.8 (92.9) | 79.2 (94.9) | 34.4 (68.3) | 41.4 (80.2) | 58.5 (68.8) | 12.6 (48.4) |
| heymeowcat Whisper-small | 3.6 (16.7) | 3.7 (16.8) | 37.0 (59.6) | 35.8 (65.3) | 68.2 (71.9) | 45.9 (77.3) |
| Lingalingeswaran Whisper-small | 9.2 (37.4) | 9.3 (37.6) | 48.8 (82.4) | 61.4 (106.5) | 67.4 (72.4) | 46.9 (78.6) |
| Qwen3-ASR-0.6B Sinhala, 28 s chunks | - | - | - | - | - | 13.0 (34.7) |

Paired bootstrap on public splits, CER(other) - CER(ours + word model):

| System | sabench | sabench_clean | yt | yt_noisy | cs | omni |
|---|---|---|---|---|---|---|
| Ours (greedy) | +2.1 [+2.0, +2.2] p=0.0001 | +2.0 [+1.9, +2.1] p=0.0001 | +1.3 [+1.0, +1.7] p=0.0001 | +2.2 [-0.3, +5.0] p=0.094 | +1.0 [+0.5, +1.5] p=0.0001 | -1.1 [-1.6, -0.5] p=0.0002 |
| Ours before noise training (teacher24) | +4.5 [+4.3, +4.6] p=0.0001 | +4.4 [+4.2, +4.5] p=0.0001 | +5.8 [+5.3, +6.4] p=0.0001 | +6.0 [+2.7, +9.9] p=0.0002 | +4.0 [+3.0, +5.0] p=0.0001 | +1.0 [+0.3, +1.6] p=0.0048 |
| Ours 12-layer int8 CPU | +3.6 [+3.5, +3.8] p=0.0001 | +3.5 [+3.4, +3.7] p=0.0001 | +4.8 [+4.3, +5.4] p=0.0001 | +5.4 [+1.9, +10.1] p=0.0016 | +5.4 [+4.5, +6.5] p=0.0001 | +1.5 [+0.8, +2.1] p=0.0001 |
| Base: omniASR-CTC-300M | +71.3 [+70.4, +72.3] p=0.0001 | +74.6 [+73.6, +75.6] p=0.0001 | +22.5 [+20.5, +24.8] p=0.0001 | +25.7 [+13.7, +38.0] p=0.0001 | +55.3 [+51.6, +58.7] p=0.0001 | +3.0 [+2.2, +3.8] p=0.0001 |
| omniASR-CTC-1B | +44.4 [+43.5, +45.4] p=0.0001 | +47.7 [+46.7, +48.8] p=0.0001 | +17.5 [+16.0, +19.1] p=0.0001 | +19.4 [+9.7, +29.6] p=0.0001 | +50.9 [+45.8, +55.8] p=0.0001 | -0.5 [-1.1, +0.2] p=0.186 |
| omniASR-LLM-300M | +10.9 [+10.6, +11.3] p=0.0001 | +11.7 [+11.2, +12.1] p=0.0001 | +19.4 [+17.4, +21.6] p=0.0001 | +17.4 [+9.8, +24.4] p=0.0001 | +64.0 [+60.3, +67.6] p=0.0001 | -0.7 [-1.5, -0.0] p=0.0406 |
| SPEAK-ASR Whisper-medium | -1.9 [-2.0, -1.7] p=0.0001 | -2.0 [-2.1, -1.8] p=0.0001 | +0.6 [-1.2, +2.4] p=0.52 | +0.0 [-10.0, +8.4] p=0.978 | +17.9 [+12.5, +23.8] p=0.0001 | +5.9 [+4.9, +6.9] p=0.0001 |
| kasunw Whisper-large-v3 | +2.2 [+2.1, +2.4] p=0.0001 | +2.1 [+2.0, +2.3] p=0.0001 | +21.3 [+19.5, +23.1] p=0.0001 | +17.2 [+9.2, +24.3] p=0.0001 | +51.7 [+45.6, +57.3] p=0.0001 | +11.4 [+10.2, +12.7] p=0.0001 |
| TriLinSL w2v-BERT 2.0 | +0.8 [+0.7, +1.0] p=0.0001 | +0.7 [+0.6, +0.9] p=0.0001 | +18.8 [+17.2, +20.4] p=0.0001 | +15.3 [+8.7, +21.0] p=0.0001 | +58.5 [+54.7, +62.0] p=0.0001 | +2.7 [+1.9, +3.5] p=0.0001 |
| TriLinSL w2v-BERT 2.0 + our word model | -0.4 [-0.6, -0.3] p=0.0001 | -0.4 [-0.6, -0.3] p=0.0001 | +18.2 [+16.6, +19.9] p=0.0001 | +15.3 [+7.5, +22.0] p=0.0001 | +58.1 [+54.3, +61.6] p=0.0001 | +2.6 [+1.7, +3.4] p=0.0001 |
| janiduchamika XLS-R | +2.1 [+1.7, +2.4] p=0.0001 | +2.6 [+2.2, +3.0] p=0.0001 | +18.4 [+16.9, +20.0] p=0.0001 | +15.4 [+7.6, +22.1] p=0.0001 | +62.2 [+58.8, +65.5] p=0.0001 | +3.3 [+2.5, +4.1] p=0.0001 |
| janiduchamika XLS-R + our word model | +1.4 [+1.1, +1.7] p=0.0001 | +2.0 [+1.6, +2.4] p=0.0001 | +16.8 [+15.2, +18.5] p=0.0001 | +12.4 [+4.1, +19.7] p=0.0032 | +62.0 [+58.7, +65.2] p=0.0001 | +1.8 [+1.0, +2.6] p=0.0001 |
| SinhaSpeech Whisper-small | +1.1 [+0.8, +1.4] p=0.0001 | +1.8 [+1.4, +2.2] p=0.0001 | -6.1 [-7.3, -5.0] p=0.0001 | -12.9 [-17.3, -8.6] p=0.0001 | +49.5 [+45.4, +53.5] p=0.0001 | +6.3 [+5.1, +7.5] p=0.0001 |
| heymeowcat Whisper-small | -0.8 [-1.0, -0.7] p=0.0001 | -0.9 [-1.1, -0.8] p=0.0001 | +25.1 [+22.6, +27.6] p=0.0001 | +20.1 [+10.5, +29.2] p=0.0001 | +65.0 [+61.5, +68.3] p=0.0001 | +36.2 [+34.5, +37.9] p=0.0001 |
| Lingalingeswaran Whisper-small | +4.7 [+4.5, +5.1] p=0.0001 | +4.7 [+4.4, +5.1] p=0.0001 | +36.9 [+33.6, +40.3] p=0.0001 | +45.7 [+24.1, +66.7] p=0.0001 | +64.2 [+58.0, +72.2] p=0.0001 | +37.3 [+35.8, +38.7] p=0.0001 |
| Qwen3-ASR-0.6B Sinhala (MLX 8-bit) | +0.1 [-0.0, +0.3] p=0.0832 | +0.1 [-0.1, +0.2] p=0.521 | +4.3 [+2.9, +5.9] p=0.0001 | +2.8 [-2.8, +8.8] p=0.343 | +6.7 [+3.6, +10.1] p=0.0001 | +25.4 [+19.2, +32.0] p=0.0001 |
| Qwen3-ASR-0.6B Sinhala, 28 s chunks | - | - | - | - | - | +3.4 [+2.0, +4.9] p=0.0001 |

## English words kept in Latin script: recall % of reference English words

| System | siwild (n words) | svab (n words) | yt (n words) | cs (n words) |
|---|---|---|---|---|
| Ours + word model | 50 | 75 | 74 | 88 |
| Ours (greedy) | 40 | 57 | 60 | 79 |
| Ours int8 CPU + word model | 52 | 77 | - | - |
| Ours int8 CPU (greedy) | 41 | 58 | - | - |
| Ours before noise training (teacher24) | 27 | 48 | 46 | 70 |
| Ours 12-layer int8 CPU | 21 | 36 | 44 | 58 |
| Ours 12-layer int8 + word model | 34 | 72 | - | - |
| Base: omniASR-CTC-300M | 4 | 7 | 1 | 8 |
| omniASR-CTC-1B | 4 | 1 | 4 | 18 |
| omniASR-LLM-300M | 0 | 2 | 0 | 0 |
| SPEAK-ASR Whisper-medium | 74 | 46 | 74 | 64 |
| SPEAK-ASR Whisper-medium, beam 5 | 74 | 42 | - | - |
| kasunw Whisper-large-v3 | 3 | 36 | 0 | 19 |
| kasunw Whisper-large-v3, beam 5 | 3 | 37 | - | - |
| TriLinSL w2v-BERT 2.0 | 0 | 0 | 0 | 2 |
| TriLinSL w2v-BERT 2.0 + our word model | 1 | 0 | 0 | 4 |
| janiduchamika XLS-R | 0 | 0 | 0 | 0 |
| janiduchamika XLS-R + our word model | 0 | 0 | 0 | 0 |
| SinhaSpeech Whisper-small | 29 | 5 | 93 | 15 |
| heymeowcat Whisper-small | 0 | 4 | 0 | 0 |
| Lingalingeswaran Whisper-small | 3 | 27 | 0 | 6 |
| Qwen3-ASR-0.6B Sinhala (MLX 8-bit) | 49 | 77 | 66 | 82 |

Reference English words per set: siwild 116, svab 132, yt 801, cs 525

SiWild per-video sign test (a better in k of n videos, p): speak 6/7 p=0.125; ft 5/6 p=0.219; stage2 5/7 p=0.453; realnoise 2/6 p=0.688; janidu 1/7 p=0.125

SiWild without English (48 clips) / with English (34): Ours + word model 9.0/15.4; Ours (greedy) 10.4/15.6; janiduchamika XLS-R + our word model 8.9/31.4; TriLinSL w2v-BERT 2.0 + our word model 10.6/31.6; SPEAK-ASR Whisper-medium 5.8/12.9; Base: omniASR-CTC-300M 15.3/34.7; omniASR-CTC-1B 12.4/29.9; Qwen3-ASR-0.6B Sinhala (MLX 8-bit) 13.8/25.5; kasunw Whisper-large-v3 14.3/35.4
  janiduchamika+WM minus ours on the clips without English: -0.1 [-1.7, +1.5] p=0.927

Babble on bank, other minus ours+WM, utterance-level bootstrap: 0 dB TriLinSL+WM +6.0 [+4.6, +7.4] p=0.0001; 5 dB TriLinSL+WM +0.6 [-0.4, +1.6] p=0.271

Word model on clips with no corpus overlap (ours+WM, all -> clean, n clean/n): siwild 11.7->12.0 (74/82); bank 4.3->4.3 (84/100); svab 8.8->8.8 (56/56); sabench 4.4->4.6 (7810/9292); yt 11.9->12.1 (382/405); cs 3.2->3.2 (62/62); omni 9.6->9.9 (73/111)

Without the two sung clips (80 clips): own-t2+LM 11.0; SPEAK-ASR/whisper-si-exp-10-medium-all 8.9; janiduchamika+LM 17.8; hf-audio/omniasr-ctc-300m-v2 23.4; SPEAK-ASR - ours -2.2 [-3.9, -0.6] p=0.006

Exact sign-flip test over SiWild videos: speak p=0.0469; ft p=0.0625; stage2 p=0.0625; realnoise p=0.469; lm p=0.281; qwen p=0.0625; janidu p=0.0312

Script-blind CER on SiWild clips without / with English: Ours + word model 6.8/9.6; Ours (greedy) 6.6/10.1; janiduchamika XLS-R + our word model 5.4/13.4; TriLinSL w2v-BERT 2.0 + our word model 6.4/13.2; SPEAK-ASR Whisper-medium 4.9/9.2; Base: omniASR-CTC-300M 9.0/15.6; omniASR-CTC-1B 7.5/11.8; Qwen3-ASR-0.6B Sinhala (MLX 8-bit) 8.6/14.7; kasunw Whisper-large-v3 9.1/14.8

With the two loanword respellings reverted: Ours + word model 11.7; SPEAK-ASR Whisper-medium 8.7; janiduchamika XLS-R + our word model 18.3; SPEAK-ASR - ours -2.96

Holm over 15 paired comparisons; key claims: ablation:fine-tuned vs base (greedy):siwild p=5e-06 -> 7.5e-05; boot:SPEAK-ASR/whisper-si-exp-10-medium-all:siwild p=0.00097 -> 0.0097; ablation:noise training (t2) vs before (teacher24):siwild p=5e-05 -> 0.00065; babble:0:tri p=0.0001 -> 0.0012; boot:janiduchamika+LM:bank p=0.00677 -> 0.0609
