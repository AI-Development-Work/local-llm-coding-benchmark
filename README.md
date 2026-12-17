<!-- INTRO-START -->
# Local LLM coding benchmark

**27 open models in 73 local runs: 48 at up to 10 tries, 25 at 2 tries, plus an engine comparison.** Aider polyglot benchmark: all 225 exercises in six languages, diff edit format. The main table has 48 runs of 27 models at up to 10 tries per exercise, thinking turned off where the model allows it. A separate older-protocol section has 25 runs of 10 models from the first campaign, 24 at 2 tries and 1 at 10 tries. Runs span 19 Nov to 11 Dec 2026, on local workstation GPUs (NVIDIA RTX PRO 6000 Blackwell, 96 GB each), 1 to 4 cards. Single-model results only. The page groups runs by model (A to Z) and has a search box that covers every section.
<!-- INTRO-END -->

## Results: up to 10 tries (main protocol)

<!-- RESULTS-TABLE-START -->
| Model | Quant | Engine | GPUs | Solved / 225 | % | First try | Mean tries | Median s | Mean s | Date | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DeepSeek | — | Maya | 1 | 207 | 92 | 81 | 1.96 | 97.8 | 170.5 | 2026-11-19 | 1 GPU + RAM; older settings (Nov 2026, temperature 0) |
| DeepSeek | — | Maya | 2 | 207 | 92 | 76 | 2.12 | 46.7 | 82.3 | 2026-11-21 | older settings (Nov 2026, temperature 0) |
| DeepSeek-V4 | IQ2_XXS | Basalt | 4 | 215 | 95.6 | 64 | 2.38 | 76.3 | 119.6 | 2026-12-07 |  |
| DeepSeek-V4 | NVFP4 | Basalt | not recorded | 208 | 92.4 | 91 | 2 | 52.1 | 82.6 | 2026-12-05 |  |
| DeepSeek-V4-Flash | FP8 | vLLM v0.35.0 | 2 | 214 | 95.1 | 65 | 2.09 | 90.2 | 132.7 | 2026-12-11 | 512k context |
| Devstral-2-123B | — | vLLM | 2 | 150 | 66.7 | 22 | 3.06 | 159 | 223.9 | 2026-12-06 | hardware speed reduced during the run, times not comparable |
| Devstral-Small-2-24B | — | vLLM | 1 | 92 | 40.9 | 6 | 3.78 | 57.3 | 98.3 | 2026-12-06 |  |
| ERNIE-5.5-Flash-Preview | MXFP4 | llama.cpp 7d9d5c35 | 4 | 186 | 82.7 | 44 | 2.61 | 59.5 | 90.1 | 2026-12-09 |  |
| GLM-5.3 | IQ3_XXS | Maya | 4 | 208 | 92.4 | 42 | 2.49 | 102 | 175.4 | 2026-12-09 |  |
| GLM-5.3-Flash | IQ2_XXS | Maya | not recorded | 209 | 92.9 | 39 | 2.89 | 26.8 | 41.4 | 2026-12-05 |  |
| GLM-5.3-Flash | NVFP4 | vLLM | 4 | 222 | 98.7 | 53 | 2.52 | 20.2 | 56.4 | 2026-12-05 | thinking could not be turned off (lowest reasoning setting used) |
| GLM-5.3-Flash | Q6_K_XL | llama.cpp b13120 | 4 | 213 | 94.7 | 51 | 2.7 | 120.2 | 248.2 | 2026-12-10 |  |
| GLM-5.3-Flash | Q6_K_XL | Maya | 4 | 215 | 95.6 | 54 | 2.6 | 39.1 | 72.1 | 2026-12-09 |  |
| GLM-5.3-Flash | Q6_K_XL | Maya 1.2.9 | 4 | 214 | 95.1 | 53 | 2.57 | 40.2 | 66 | 2026-12-10 |  |
| gpt-oss-120b | MXFP4 | vLLM | 1 | 197 | 87.6 | 37 | 2.62 | 47.9 | 68.4 | 2026-12-06 | thinking could not be turned off (lowest reasoning setting used) |
| Hy3 | NVFP4/FP8 | vLLM | 4 | 209 | 92.9 | 62 | 2.2 | 40.4 | 71 | 2026-12-07 |  |
| Laguna-S-2.1 | FP8 | vLLM | 2 | 182 | 80.9 | 27 | 3.09 | 38.7 | 82.1 | 2026-12-08 |  |
| Laguna-S-2.1 | NVFP4 | vLLM | 2 | 175 | 77.8 | 34 | 2.97 | 39.9 | 79 | 2026-12-07 |  |
| Llama-4-Scout-17B-16E | W4A16 | vLLM | 1 | 39 | 17.3 | 5 | 3.95 | 68.2 | 89.7 | 2026-12-06 | most failures were malformed diff edits |
| MiMo-V2.6-Flash | FP8 | vLLM | 4 | 190 | 84.4 | 22 | 3.11 | 41.8 | 68.8 | 2026-12-09 |  |
| MiniMax-M3 | — | vLLM | 4 | 204 | 90.7 | 40 | 2.77 | 32 | 96.4 | 2026-12-06 |  |
| Mistral-Small-4 | — | vLLM | 1 | 78 | 34.7 | 5 | 3.78 | 30.5 | 40.6 | 2026-12-06 |  |
| Ornith-1.5-122B | FP8 | vLLM | 2 | 204 | 90.7 | 57 | 2.41 | 28.5 | 57 | 2026-12-07 |  |
| Qwen3-235B-Instruct | NVFP4 | vLLM | 2 | 171 | 76 | 48 | 2.35 | 53.9 | 75.6 | 2026-12-06 |  |
| Qwen3-Coder-Next | FP8 | vLLM | 2 | 168 | 74.7 | 79 | 1.76 | 20.1 | 59.2 | 2026-12-06 |  |
| Qwen3.5-35B | FP8 | vLLM | 1 | 170 | 75.6 | 76 | 1.91 | 11.7 | 43.7 | 2026-12-06 |  |
| Qwen3.5-122B-A10B | NVFP4 | vLLM | 2 | 204 | 90.7 | 97 | 1.89 | 18.9 | 116.4 | 2026-12-06 |  |
| Qwen3.5-397B-A17B | NVFP4 | SGLang | 4 | 217 | 96.4 | 126 | 1.69 | 21.2 | 41.4 | 2026-12-08 |  |
| Qwen3.5-397B-A17B | NVFP4 | SGLang v1.0.0 | 4 | 213 | 94.7 | 126 | 1.61 | 20.1 | 41.9 | 2026-12-10 |  |
| Qwen3.5-397B-A17B | NVFP4 | TensorRT-LLM 1.3.0 | 4 | 219 | 97.3 | 132 | 1.72 | 24.1 | 48.4 | 2026-12-11 |  |
| Qwen3.5-397B-A17B | NVFP4 | vLLM | 4 | 219 | 97.3 | 130 | 1.69 | 17.9 | 39.5 | 2026-12-05 |  |
| Qwen3.5-397B-A17B | NVFP4 | vLLM v0.35.0 | 4 | 216 | 96 | 127 | 1.66 | 20.8 | 37.7 | 2026-12-10 |  |
| Qwen3.5-397B-A17B | Q4_K_M | llama.cpp | 4 | 217 | 96.4 | 128 | 1.67 | 66.2 | 120.4 | 2026-12-07 |  |
| Qwen3.5-397B-A17B | Q4_K_M | llama.cpp b13120 | 4 | 221 | 98.2 | 134 | 1.77 | 71.1 | 137.6 | 2026-12-10 |  |
| Qwen3.6-27B (dense) | BF16 | vLLM | 1 | 203 | 90.2 | 64 | 2.22 | 94.2 | 159.4 | 2026-12-07 |  |
| Qwen3.8-27B | BF16 | vLLM | 1 | 189 | 84 | 32 | 2.65 | 144 | 282.7 | 2026-12-06 |  |
| Qwen3.8-27B | FP8 | — | not recorded | 190 | 84.4 | 42 | 2.64 | 68 | 144.4 | 2026-11-19 | older settings (Nov 2026, temperature 0) |
| Qwen3.8-27B | FP8 | vLLM | 1 | 184 | 81.8 | 38 | 2.59 | 104.3 | 192.4 | 2026-12-06 |  |
| Qwen3.8-27B | NVFP4 | vLLM | 1 | 186 | 82.7 | 30 | 2.73 | 58.5 | 96.6 | 2026-12-06 |  |
| Qwen3.8-27B-Turbo | — | vLLM | 1 | 188 | 83.6 | 50 | 2.34 | 74.8 | 104.1 | 2026-12-06 |  |
| Qwen3.8-Flash-Next | — | Basalt | not recorded | 204 | 90.7 | 86 | 1.81 | 13.6 | 23 | 2026-11-22 | older settings (Nov 2026, temperature 0) |
| Qwen3.8-Flash-Next | IQ2_XS | Maya | not recorded | 205 | 91.1 | 78 | 1.93 | 71.9 | 116 | 2026-11-24 | older settings (Nov 2026, temperature 0) |
| Qwen3.8-Flash-Next | NVFP4 | SGLang | 1 | 209 | 92.9 | 74 | 2.11 | 33.6 | 59.1 | 2026-12-07 |  |
| Qwen3.8-Flash-Next | NVFP4 | vLLM | not recorded | 201 | 89.3 | 81 | 1.89 | 22.4 | 39.4 | 2026-11-23 | older settings (Nov 2026, temperature 0) |
| Qwen3.8-Flash-Next | NVFP4 | vLLM | 2 | 205 | 91.1 | 85 | 1.91 | 21.5 | 37.2 | 2026-12-07 |  |
| Qwen3.8-Flash-Next | Q8 | Strata | not recorded | 202 | 89.8 | 78 | 1.92 | 13.1 | 23.8 | 2026-11-22 | older settings (Nov 2026, temperature 0) |
| Qwen4-35B | FP8 | vLLM | 1 | 174 | 77.3 | 16 | 3.66 | 25.8 | 34.7 | 2026-12-06 | hardware speed reduced during the run, times not comparable |
| Reflection Beam 1.0 | NVFP4 | vLLM | 4 | 211 | 93.8 | 49 | 2.55 | 38.9 | 56 | 2026-12-08 | thinking could not be turned off (lowest reasoning setting used) |
<!-- RESULTS-TABLE-END -->

How to read the table: Solved is exercises passed out of 225 within up to 10 tries; % is solved divided by 225. First try is exercises passed on the first attempt. Mean tries is the average number of attempts per solved exercise. Median s and mean s are wall-clock seconds to a correct answer. GPUs is the number of GPUs used. Engine is the inference engine, with its version where recorded. Date is the day the run finished.

Standard: all 225 exercises, up to 10 tries, diff edit format, thinking turned off where the model allows it. Each model runs with its maker's recommended sampling settings from 7 Dec 2026; runs dated before 7 Dec 2026 used temperature 0; check the Date column. Speed is not comparable across GPU counts or engines.

## Older protocol: 2 tries

These runs come from the first campaign (19 Nov to 1 Dec 2026) and are kept in the archived repository [aimos-benchmark-results](https://github.com/AI-Development-Work/aimos-benchmark-results). Each row says how many tries it used: 24 rows used **2 tries** (an exercise counts as solved if it passes on the first or second attempt, as the published Aider leaderboard scores), and one row (Qwen3.8-Flash-Next Q8_0, Basalt, 24 Nov) used **10 tries**. Two-try scores are **not comparable** with the up-to-10-tries table above. Same harness, all 225 exercises, diff edit format. The thinking setting is shown per row. "not recorded" means the source does not give the value (first-try counts for some runs; the GPU number for the 10-try Basalt row, whose source gives conflicting GPU numbers); "not stated" means the quant is not given in the source. Where a solved count was derived from a published percentage, the note says so. Each row links to its source line. Incomplete runs, a run with a different edit format and a run with a reply-length cap are not listed.

<!-- OLD-TABLE-START -->
| Model | Quant | Engine | GPUs | Tries | Thinking | Solved / 225 | % | First try | Date | Note | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DeepSeek | 2-bit | Maya | 1 | 2 | off | 153 | 68 | 72 | 2026-11-19 | DeepSeek-V4.1-Flash-1017; 1 GPU plus system RAM | [RESULTS.md:9](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L9) |
| DeepSeek | 2-bit | Maya | 1 | 2 | on | 193 | 85.8 | 85 | 2026-11-20 | DeepSeek-V4.1-Flash-1017; 1 GPU plus system RAM; request timeout 1800 s | [RESULTS.md:10](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L10) |
| DeepSeek | IQ2_XXS | Maya | 2 | 2 | off | 156 | 69.3 | 79 | 2026-11-21 | DeepSeek-V4.1-Flash-1017 | [RESULTS.md:88](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L88) |
| DeepSeek | UD-IQ2_XXS | Basalt v0.5.5 | 2 | 2 | off | 149 | 66.2 | 78 | 2026-11-30 | DeepSeek-V4.1-Flash-1017; 2 GPUs plus system RAM | [RESULTS.md:206](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L206) |
| Devstral-Small-2-24B | not stated | vLLM | 1 | 2 | default | 31 | 13.8 | 8 | 2026-11-20 | continued after a watchdog stop at 212 exercises | [RESULTS.md:13](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L13) |
| gpt-oss-120b | not stated | vLLM | 1 | 2 | default | 120 | 53.3 | 35 | 2026-11-20 | quant and thinking setting not stated in the source | [RESULTS.md:14](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L14) |
| Laguna-S-2.1 | FP8 | vLLM | 2 | 2 | off | 105 | 46.7 | not recorded | 2026-11-23 | Poolside Laguna S 2.1 | [RESULTS.md:169](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L169) |
| Laguna-S-2.1 | NVFP4 | vLLM | 2 | 2 | off | 100 | 44.4 | not recorded | 2026-11-23 | Poolside Laguna S 2.1 | [RESULTS.md:168](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L168) |
| Mistral-Small-4 | NVFP4 | vLLM | 1 | 2 | default | 34 | 15.1 | 10 | 2026-11-20 | 119B; 25 malformed responses (6.2% of exercises) | [RESULTS.md:12](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L12) |
| Qwen3-235B-Instruct | NVFP4 | vLLM | 2 | 2 | non-thinking | 121 | 53.8 | 47 | 2026-11-20 | Qwen3-235B-A22B-Instruct-2507; 62 malformed responses | [RESULTS.md:15](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L15) |
| Qwen3.5-397B-A17B | Q4_K_M | llama.cpp | 2 | 2 | off | 190 | 84.4 | 131 | 2026-11-21 | 2 GPUs plus system RAM (18 layers' experts in RAM) | [RESULTS.md:71](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L71) |
| Qwen3.8-27B | BF16 | vLLM | 1 | 2 | off | 113 | 50.2 | 39 | 2026-11-19 | second attempt; the first attempt was invalid (download stall in the test harness) | [RESULTS.md:11](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L11) |
| Qwen3.8-27B | BF16 | vLLM | 1 | 2 | on | 169 | 75.1 | 74 | 2026-11-22 | run resumed after a container-name collision | [RESULTS.md:198](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L198) |
| Qwen3.8-27B | FP8 | vLLM | 1 | 2 | off | 114 | 50.7 | 36 | 2026-11-19 |  | [RESULTS.md:7](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L7) |
| Qwen3.8-27B | FP8 | vLLM | 1 | 2 | on | 156 | 69.3 | 72 | 2026-11-20 | request timeout 1800 s | [RESULTS.md:8](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L8) |
| Qwen3.8-27B | NVFP4 | vLLM | 1 | 2 | off | 96 | 42.7 | 38 | 2026-11-21 |  | [RESULTS.md:103](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L103) |
| Qwen3.8-27B | NVFP4 | vLLM | 1 | 2 | on | 160 | 71.1 | not recorded | 2026-11-22 |  | [RESULTS.md:111](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L111) |
| Qwen3.8-27B-Turbo | BF16 | vLLM | 1 | 2 | off | 118 | 52.4 | 52 | 2026-12-01 | community fine-tune, training data unverified; 224 of 225 finished, the unfinished exercise counted as failed; run dated 30 Nov to 1 Dec | [RESULTS.md:219](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L219) |
| Qwen3.8-Flash-Next | IQ2_XS | Maya | 1 | 2 | off | 165 | 73.3 | not recorded | 2026-11-24 | unsloth UD 2-bit; 4 threads | [RESULTS.md:188](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L188) |
| Qwen3.8-Flash-Next | NVFP4 | vLLM v0.34.0 | 2 | 2 | off | 164 | 72.9 | 86 | 2026-11-23 |  | [RESULTS.md:178](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L178) |
| Qwen3.8-Flash-Next | Q8_0 | Basalt v0.5.5 | 1 | 2 | off | 162 | 72 | not recorded | 2026-11-23 | 1 GPU plus system RAM; 1 thread; solved count derived from 72.0% of 225 | [RESULTS.md:149](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L149) |
| Qwen3.8-Flash-Next | Q8_0 | Basalt v0.5.5 | 1 | 2 | off | 160 | 71.1 | not recorded | 2026-11-23 | 1 GPU plus system RAM; 4 requests at once with speculative decoding on; solved count derived from 71.1% of 225 | [RESULTS.md:160](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L160) |
| Qwen3.8-Flash-Next | Q8_0 | Basalt v0.5.5 | not recorded | 10 | off | 205 | 91.1 | 90 | 2026-11-24 | 1 GPU plus system RAM; 1 thread; a 10-try run; 76.9% of exercises within the first two tries; GPU number: the source gives conflicting values | [RESULTS.md:187](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L187) |
| Qwen3.8-Flash-Next | Q8_0 | Strata 0.1.64 | 1 | 2 | off | 167 | 74.2 | 79 | 2026-11-22 | 1 GPU plus system RAM | [RESULTS.md:132](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L132) |
| Qwen3.8-Flash-Next | Q8_0 | Strata 0.1.64 | 1 | 2 | on | 193 | 85.8 | not recorded | 2026-11-23 | 1 GPU plus system RAM; solved count derived from 85.8% of 225 | [RESULTS.md:154](https://github.com/AI-Development-Work/aimos-benchmark-results/blob/main/RESULTS.md#L154) |
<!-- OLD-TABLE-END -->

## Time to a correct solution

Share of all 225 exercises solved within N minutes of starting (per-exercise wall time, all tries included; 4 parallel sessions share the GPU, so times are under load). Complete 225-exercise runs. Source: RESULTS.md in the archived repository.

<!-- TTS-TABLE-START -->
| Run | Benchmark (2 tries) | Solved (final) | Median time to solve | Within 5 min | Within 10 min | Within 30 min |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash thinking OFF — retry run (up to 10 tries; separate run) | 72.0% | 92.0% | 1.6 min | 78.7% | 89.8% | 91.6% |
| Qwen3.8-Flash-Next Q8_0 on Strata, thinking OFF — retry run (up to 10 tries; separate run) | 73.8% | 89.8% | 0.2 min | 89.8% | 89.8% | 89.8% |
| Qwen3.8-Flash-Next Q8_0 on Basalt, thinking OFF — retry run (up to 10 tries; separate run) | 75.1% | 90.7% | 0.2 min | 90.7% | 90.7% | 90.7% |
| Qwen3.8-27B FP8 thinking OFF — retry run (up to 10 tries; separate run) | 48.0% | 84.4% | 1.1 min | 74.7% | 82.7% | 84.4% |
| DeepSeek-V4.1-Flash thinking ON, 2 tries | 85.8% | 85.8% | 8.8 min | 30.2% | 45.8% | 73.8% |
| Qwen3.5-397B-A17B Q4_K_M thinking OFF, 2 tries | 84.4% | 84.4% | 6.2 min | 33.8% | 63.6% | 79.1% |
| Qwen3.8-27B BF16 thinking ON, 2 tries | 75.1% | 75.1% | 7.3 min | 27.1% | 45.3% | 68.4% |
| Qwen3.8-27B NVFP4 thinking ON, 2 tries | 71.1% | 71.1% | 3.3 min | 42.7% | 63.6% | 68.9% |
| Qwen3.8-27B FP8 thinking ON, 2 tries | 69.3% | 69.3% | 4.0 min | 39.1% | 53.3% | 68.9% |
| DeepSeek-V4.1-Flash thinking OFF — standard benchmark run (2 tries) | 68.0% | 68.0% | 1.7 min | 61.3% | 67.1% | 68.0% |
| Qwen3-235B-A22B-Instruct-2507 NVFP4, 2 tries | 53.8% | 53.8% | 0.7 min | 53.3% | 53.8% | 53.8% |
| gpt-oss-120b, 2 tries | 53.3% | 53.3% | 0.7 min | 52.4% | 52.9% | 53.3% |
| Qwen3.8-27B FP8 thinking OFF — standard benchmark run (2 tries) | 50.7% | 50.7% | 0.8 min | 48.4% | 50.7% | 50.7% |
| Qwen3.8-27B NVFP4 thinking OFF, 2 tries | 42.7% | 42.7% | 0.5 min | 42.2% | 42.7% | 42.7% |
| Qwen3.8-27B BF16 thinking OFF, 2 tries | 50.2% | 50.2% | 1.3 min | 43.1% | 48.4% | 50.2% |
| Mistral Small 4 119B NVFP4, 2 tries | 15.1% | 15.1% | 0.2 min | 15.1% | 15.1% | 15.1% |
| Devstral Small 2 24B, 2 tries | 13.8% | 13.8% | 0.4 min | 13.8% | 13.8% | 13.8% |
<!-- TTS-TABLE-END -->

![Time to a correct solution, all runs in the archived repository](images/time_to_solution.png)

## Engines

Engines used or evaluated, from the archived repository's ENGINES.md. The raw run logs stay in the archived repository: [logs](https://github.com/AI-Development-Work/aimos-benchmark-results/tree/main/logs).

<!-- ENGINES-START -->
| Engine | What it is | Models | Where it shines | Limits seen |
|---|---|---|---|---|
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | The general-purpose GGUF engine; CPU+GPU, every quant format | Almost all | Runs anything; MoE expert offload (`--n-cpu-moe`) lets models larger than VRAM run at all | Offloads whole layers' experts, not the hot ones; slow when experts live in RAM (Qwen3.5-397B: ~18 tok/s, GPUs ~10% busy) |
| [vLLM](https://github.com/vllm-project/vllm) | High-throughput production server | Most HF checkpoints; FP8/NVFP4 on Blackwell | Fastest when the whole model fits in VRAM; batching, prefix caching | Needs the model fully in VRAM; new architectures need dedicated images (Qwen3.8-Flash-Next: `vllm/vllm-openai:qwen38-flash-next`) |
| [SGLang](https://github.com/sgl-project/sglang) | High-throughput server, strong on structured/agentic workloads | Most HF checkpoints | Day-0 support for new models | Same VRAM constraint as vLLM |
| [Project Maya](https://github.com/mw00/project-maya) | Engine for very large MoE models on a few GPUs | DeepSeek, GLM, MiniMax, Qwen3.8-Flash-Next | Expert placement by available VRAM; fair scheduling across parallel requests; per-request context | Ran 2-bit DeepSeek fully on 2 GPUs at ~72 tok/s (single request) |
| [Strata](https://github.com/Niko1221/Strata) | Single-model engine for Qwen3.8-Flash-Next, built on llama.cpp/ggml | Qwen3.8-Flash-Next only | Hot experts in VRAM, cold in RAM/SSD, CPU computes missing experts in parallel; MTP speculative decoding; one-click install | One model; tuned for 12–24 GB consumer GPUs |
| [Basalt](https://github.com/jesdga95/basalt) | Strata fork tuned for NVIDIA Blackwell | Qwen3.8-Flash-Next only | Blackwell (sm_120) kernels, second GPU as a peer expert tier, single-file `.basalt` packs; author reports 2.6× Strata on a 5090 + 5060 Ti | One model; context shared across parallel slots |

What the runs show:

1. The same 2-bit DeepSeek model, thinking off, up to 10 tries: 88.4% of exercises solved within 5 minutes on 2 GPUs against 78.7% on 1 GPU plus system RAM.
2. Qwen3.5-397B-A17B Q4_K_M with 18 layers' experts in system RAM decoded at about 18.5 tokens/s for one request (GPUs about 10% utilized).
3. Quantization: 2-bit DeepSeek scored 69.3% in two tries on 2 GPUs. Qwen3.8-27B, thinking off, scored 50.7% at FP8 and 42.7% at NVFP4 (about 8 points lower).
4. Time to a correct solution: DeepSeek 2-bit with thinking off solved 78.7% within 5 minutes (1 GPU plus RAM, up to 10 tries); with thinking on, 30.2% (2 tries).
5. Malformed edits cost accuracy: Qwen3-235B-A22B-Instruct-2507 NVFP4 had 62 malformed responses in its two-try run.
6. Same model, two engines (Qwen3.8-Flash-Next Q8_0, up to 10 tries, thinking off): Basalt 90.7% in 2h40m, Strata 89.8% in 3h24m.
<!-- ENGINES-END -->

Live page: https://ai-development-work.github.io/local-llm-coding-benchmark/

Playbook: [Working in my repository: a playbook for coding models](docs/Frontier-LLM-Repository-Playbook.md), how I want coding models to work in a repository.

The tables are generated from `rows.json` and `extras.json` by `tools/build_readme_table.py`; `tools/check_sources.py` checks every number against the archived repository's file and line.

© 2026 Dr. Brian K. Hudes, licensed CC BY-NC 4.0 (see [LICENSE](LICENSE)).

How to cite: Hudes, B. K. (2026). Local LLM coding benchmark: Aider polyglot, 225 exercises. Version of 12 Dec 2026.
