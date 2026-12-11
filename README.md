# Local LLM coding benchmark

A results table of 48 runs of 27 open-weight language models, run locally on workstation GPUs against the Aider polyglot coding benchmark: all 225 exercises in six languages, up to 10 tries per exercise, diff edit format, thinking turned off where the model allows it. Each model runs with its maker's recommended sampling settings; runs before 7 Dec 2026 used temperature 0. Metrics are exercises solved, tries to a correct answer, and seconds to a correct answer. Single-model results only. The page groups runs by model (A to Z) and has a search box for model, size and engine.

## Results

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

Standard: all 225 exercises, up to 10 tries, diff edit format, thinking turned off where the model allows it. Each model runs with its maker's recommended sampling settings from 7 Dec 2026; runs dated before 7 Dec 2026 used temperature 0; check the Date column. Speed is not comparable across GPU counts or engines. The table is generated from `rows.json` by `tools/build_readme_table.py`.

Live page: https://ai-development-work.github.io/local-llm-coding-benchmark/

© 2026 Dr. Brian K. Hudes, licensed CC BY-NC 4.0 (see [LICENSE](LICENSE)).

How to cite: Hudes, B. K. (2026). Local LLM coding benchmark: Aider polyglot, 225 exercises. Version of 11 Dec 2026.
