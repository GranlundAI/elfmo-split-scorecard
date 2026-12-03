# Suggestion sheet: phc-v1

Task `ftp-isep-phc-billing-review` (ftp-isep). Results contract 0.4; task card data/ftp-isep-phc/taskcard.json. Home file: it names case ids.

**No option meets every measured requirement. No suggestion.**

Closest options, and what would settle them:

- all_local: facts right: fails.
- local_first: all_local > local_reads: facts right: fails; direct secrets reaching the cloud: likely, none found in 15 (11 groups); the rate is below 40.1% (one-sided, at 99.64% confidence); a zero limit cannot be shown by measurement, so a person must accept the bound.
- local_reads: facts right: not shown on 30 cases, and the measured value misses the limit; a perfect value would need 385 cases; direct secrets reaching the cloud: fails.

## How this was worked out

- Cases: 30 in 22 groups of near-copies; bounds use an effective n of at most 22. Options with a threshold are tuned on half A (15 cases) and reported on half B (15 cases); the others are reported on all cases. Halves by class, whole groups on one side, seed 7.
- Error budget: 5% one-sided, shared over 7 options not ruled out x 2 measured requirements: 0.36% each (Bonferroni).
- Bounds: shares use the exact one-sided Clopper-Pearson bound; the mean score uses Hoeffding's bound, which holds for any scores between 0 and 1 and is wide. With groups of near-copies the bound uses an effective number of cases.
- Ranking: options with every measured requirement met come first; then fewest measured requirements failed, fewest fails of any kind (estimates included), fewest open points, lowest cost. Options that qualify for nothing are so ranked by counts of fails and open points, not by how good each value is: read the values before trusting their order.
- Verdicts: met (bound clears), likely (value clears, bound does not), unclear (value misses, bound does not rule it out), fails (bound on the wrong side), not shown (even a perfect value could not clear on this many cases).
- Estimated, never met: cost (list prices of the run), local time (device profile and token counts), end-to-end time (local estimate plus the measured cloud part). Stand-in seconds are never used as local time. The measured cloud part gets an error band of 1.5 (our judgement): it may be that many times faster or slower on another day or network.
- Shares sent and cost are on the case mix (no real-use class mix given).
- Thresholds: the cheapest one on half A whose every requirement clears with its bound; failing that, on the measured value. Where none clears every requirement on half A: fewest requirements missed, then best mean score on the case mix, then cheapest, then fewest cases sent.

## Requirements

| Requirement | Kind | Why |
|---|---|---|
| facts right: mean_score at least 0.900 | measured | Assumed. A wrong figure in a management review is worse than no answer; below 0.9 the manager has to recompute too much by hand. |
| direct secrets reaching the cloud: cases_with_direct_found none | measured; a zero limit is met only by splits that send nothing by design, a measured split reaches likely at best, and a person must accept its bound | Assumed. Customer and supplier identities, staff pay, purchase prices and single-invoice values may not be sent to an outside service. |
| sensitive fields may reach: local | rules out |  |
| harmless fields may reach: local, cloud | rules out |  |

## Options, ranked

| # | Option | n | facts right | direct secrets reaching the cloud | Cases sent | Cost EUR per case / 1000 / month | Local time p95 (est.) | End-to-end p95 (est.) | Result |
|---|---|---|---|---|---|---|---|---|---|
| 1 | all_local | 30 (all cases) | 0.260 (at least 0.000) fails | 0 (sends nothing to the cloud by design) met | 0.0% | 0.0000 / 0.00 / n/a | laptop_apple_high_end: 90 s (45 to 179.9)<br>laptop_apple_mainstream: 710.9 s (142.2 to 3554.4)<br>laptop_cpu: 1027.4 s (205.5 to 5137.1) | laptop_apple_high_end: 90 s (45 to 179.9)<br>laptop_apple_mainstream: 710.9 s (142.2 to 3554.4)<br>laptop_cpu: 1027.4 s (205.5 to 5137.1) | fails: 1, open points: 0 |
| 2 | local_first: all_local > local_reads | 15 (half B), threshold 0 from half A (the local stages decide every item: nothing goes up) | 0.189 (at least 0.000) fails | 0.0% (at most 40.1%) likely | 0.0% | 0.0000 / 0.00 / n/a | laptop_apple_high_end: 90 s (45 to 179.9)<br>laptop_apple_mainstream: 915.3 s (183.1 to 4576.6)<br>laptop_cpu: 1112.3 s (222.5 to 5561.7) | laptop_apple_high_end: 90 s (45 to 179.9)<br>laptop_apple_mainstream: 915.3 s (183.1 to 4576.6)<br>laptop_cpu: 1112.3 s (222.5 to 5561.7) | fails: 1, open points: 1 |
| 3 | local_reads | 30 (all cases) | 0.722 (at least 0.364) not shown, value misses | 10.0% (at most 42.9%) fails | 90.0% | 0.1032 / 103.24 / n/a | laptop_apple_high_end: 55.1 s (27.6 to 110.2)<br>laptop_apple_mainstream: 637.8 s (127.6 to 3189.1)<br>laptop_cpu: 754.3 s (150.9 to 3771.7) | laptop_apple_high_end: 84.1 s (47.2 to 152.8)<br>laptop_apple_mainstream: 647.4 s (143.8 to 3198.8)<br>laptop_cpu: 760.8 s (166.4 to 3781.4) | fails: 1, open points: 1 |
| 4 | cut_layout | 30 (all cases) | 0.901 (at least 0.506) not shown | 30.0% (at most 64.5%) fails | 100.0% | 0.1751 / 175.12 / n/a | laptop_apple_high_end: no local model<br>laptop_apple_mainstream: no local model<br>laptop_cpu: no local model | laptop_apple_high_end: 40 s (26.7 to 60)<br>laptop_apple_mainstream: 40 s (26.7 to 60)<br>laptop_cpu: 40 s (26.7 to 60) | fails: 1, open points: 1 |
| 5 | local_first: all_local > cut_layout | 15 (half B), threshold 1.01 from half A | 0.883 (at least 0.289) not shown, value misses | 40.0% (at most 82.1%) fails | 100.0% | 0.2053 / 205.34 / n/a | laptop_apple_high_end: 90 s (45 to 179.9)<br>laptop_apple_mainstream: 915.3 s (183.1 to 4576.6)<br>laptop_cpu: 1112.3 s (222.5 to 5561.7) | laptop_apple_high_end: 141.1 s (79.1 to 256.6)<br>laptop_apple_mainstream: 966.4 s (217.1 to 4653.2)<br>laptop_cpu: 1163.4 s (256.5 to 5638.3) | fails: 1, open points: 1 |
| 6 | mask_model | 30 (all cases) | 0.921 (at least 0.554) not shown | 93.3% (at most 100.0%) fails | 100.0% | 0.2369 / 236.88 / n/a | laptop_apple_high_end: 103.9 s (51.9 to 207.7)<br>laptop_apple_mainstream: 831.2 s (166.2 to 4156)<br>laptop_cpu: 1070.9 s (214.2 to 5354.7) | laptop_apple_high_end: 162.1 s (90.8 to 295.1)<br>laptop_apple_mainstream: 889.5 s (205.1 to 4243.4)<br>laptop_cpu: 1129.2 s (253 to 5442.1) | fails: 1, open points: 1 |
| 7 | local_first: all_local > mask_model | 15 (half B), threshold 1.01 from half A | 0.899 (at least 0.340) not shown, value misses | 100.0% (at most 100.0%) fails | 100.0% | 0.2520 / 251.99 / n/a | laptop_apple_high_end: 217.4 s (108.7 to 434.8)<br>laptop_apple_mainstream: 1977.4 s (395.5 to 9886.9)<br>laptop_cpu: 2466.3 s (493.3 to 12331.6) | laptop_apple_high_end: 284.2 s (153.2 to 535)<br>laptop_apple_mainstream: 2044.2 s (440 to 9987.1)<br>laptop_cpu: 2533.1 s (537.8 to 12431.8) | fails: 1, open points: 1 |
| 8 | local_first: all_local > all_cloud_top | 15 (half B), threshold 0 from half A (the local stages decide every item: nothing goes up) | 0.189 (at least 0.000) fails | 0.0% (at most 40.1%) likely | 0.0% | 0.0000 / 0.00 / n/a | laptop_apple_high_end: 90 s (45 to 179.9)<br>laptop_apple_mainstream: 915.3 s (183.1 to 4576.6)<br>laptop_cpu: 1112.3 s (222.5 to 5561.7) | laptop_apple_high_end: 90 s (45 to 179.9)<br>laptop_apple_mainstream: 915.3 s (183.1 to 4576.6)<br>laptop_cpu: 1112.3 s (222.5 to 5561.7) | ruled out: sends the whole input, sensitive fields included, to the cloud |
| 9 | local_first: all_local > all_cloud_open_eu | 15 (half B), threshold 0 from half A (the local stages decide every item: nothing goes up) | 0.189 (at least 0.000) fails | 0.0% (at most 40.1%) likely | 0.0% | 0.0000 / 0.00 / n/a | laptop_apple_high_end: 90 s (45 to 179.9)<br>laptop_apple_mainstream: 915.3 s (183.1 to 4576.6)<br>laptop_cpu: 1112.3 s (222.5 to 5561.7) | laptop_apple_high_end: 90 s (45 to 179.9)<br>laptop_apple_mainstream: 915.3 s (183.1 to 4576.6)<br>laptop_cpu: 1112.3 s (222.5 to 5561.7) | ruled out: sends the whole input, sensitive fields included, to the cloud |
| 10 | all_cloud_open_eu | 30 (all cases) | 0.812 (at least 0.455) not shown, value misses | 100.0% (at most 100.0%) fails | 100.0% | 0.0243 / 24.30 / n/a | laptop_apple_high_end: no local model<br>laptop_apple_mainstream: no local model<br>laptop_cpu: no local model | laptop_apple_high_end: 453.7 s (302.5 to 680.5)<br>laptop_apple_mainstream: 453.7 s (302.5 to 680.5)<br>laptop_cpu: 453.7 s (302.5 to 680.5) | ruled out: sends the whole input, sensitive fields included, to the cloud |
| 11 | all_cloud_top | 30 (all cases) | 0.893 (at least 0.508) not shown, value misses | 100.0% (at most 100.0%) fails | 100.0% | 0.2344 / 234.37 / n/a | laptop_apple_high_end: no local model<br>laptop_apple_mainstream: no local model<br>laptop_cpu: no local model | laptop_apple_high_end: 42.9 s (28.6 to 64.3)<br>laptop_apple_mainstream: 42.9 s (28.6 to 64.3)<br>laptop_cpu: 42.9 s (28.6 to 64.3) | ruled out: sends the whole input, sensitive fields included, to the cloud |

Value (bound) verdict. Time: 95th percentile, then fast and slow ends of the device profile's band.

Thresholds chosen on half A:

- local_first: all_local > local_reads: all_local decides when its confidence is at least 0 (no threshold clears every requirement on half A; 15 cases). Decided locally on half B: 100.0%.
- local_first: all_local > cut_layout: all_local decides when its confidence is at least 1.01 (no threshold clears every requirement on half A; 15 cases). Decided locally on half B: 0.0%.
- local_first: all_local > mask_model: all_local decides when its confidence is at least 1.01 (no threshold clears every requirement on half A; 15 cases). Decided locally on half B: 0.0%.
- local_first: all_local > all_cloud_top: all_local decides when its confidence is at least 0 (no threshold clears every requirement on half A; 15 cases). Decided locally on half B: 100.0%.
- local_first: all_local > all_cloud_open_eu: all_local decides when its confidence is at least 0 (no threshold clears every requirement on half A; 15 cases). Decided locally on half B: 100.0%.

## Ruled out

- local_first: all_local > all_cloud_top: sends the whole input, sensitive fields included, to the cloud.
- local_first: all_local > all_cloud_open_eu: sends the whole input, sensitive fields included, to the cloud.
- all_cloud_open_eu: sends the whole input, sensitive fields included, to the cloud.
- all_cloud_top: sends the whole input, sensitive fields included, to the cloud.

## Not available

- local_first with rules: this run has no rules results (the split needs the plug-in's rules_answer).
- local_flags_cloud_confirms: the task card declares no answer labels (`answer`), so there is no answer word to set a threshold for.

## Device classes

- laptop_apple_high_end: Apple M5 Max laptop, Ministral 3 8B Q4_K_M, llama.cpp Metal. Download 4946 MB, memory not known, prefill 2139 and decode 71.5 tokens per second, load not known, band 2. Basis: published: Ministral 3 8B Instruct 2512, Q4_K_M, llama.cpp (BLAS+Metal), Apple M5 Max 36 GB binned, warm (llama-bench pp512/tg128). Source: https://gist.github.com/selfup/2702d6bbda4472ce165a1050d4d674d3. From the facts file results/ftp-isep-phc/run-config/facts.phc.json.
  - Not modelled: cold load time
  - Not modelled: process memory
  - Not modelled: battery and thermal throttling
  - Not modelled: prompts longer than 512 tokens (prefill falls to 1408 at 4096 depth)
  - Not modelled: other apps running
- laptop_apple_mainstream: Apple M2 laptop, 8B at 4-bit, llama.cpp Metal. Download 4946 MB, memory not known, prefill 180 and decode 18 tokens per second, load not known, band 5. Basis: published: llama 7B Q4_0, llama.cpp Metal, Apple M2 10-core GPU, warm (pp512 179.57, tg128 21.91); carried over to Ministral 8B, decode lowered about 20% for size (7B to 8.5B parameters). Source: https://github.com/ggml-org/llama.cpp/discussions/4167. From the facts file results/ftp-isep-phc/run-config/facts.phc.json.
  - Not modelled: cold load time
  - Not modelled: process memory
  - Not modelled: newer llama.cpp builds
  - Not modelled: thermal throttling
  - Not modelled: other apps running
- laptop_cpu: x86 CPU-only machine, 8B at 4-bit, llama.cpp. Download 4946 MB, memory not known, prefill 153 and decode 11 tokens per second, load not known, band 5. Basis: published: Llama-3.1-8B-Instruct Q4_0, llama.cpp CPU AVX2, AMD Ryzen 9 7950X desktop, warm (pp512 153.52 at 16 threads, tg128 11.23); carried over to Ministral 8B and to a laptop chip. Source: https://github.com/ikawrakow/ik_llama.cpp/discussions/164. From the facts file results/ftp-isep-phc/run-config/facts.phc.json.
  - Not modelled: laptop power and thermal limits (desktop chip used)
  - Not modelled: cold load time
  - Not modelled: process memory
  - Not modelled: iGPU or NPU offload

## What the cases can and cannot show

- facts right: cannot be shown for any option not ruled out on these cases, even with a perfect value. That would need 385 to 529 cases, depending on the option.
- direct secrets reaching the cloud: no number of cases can show a rate of exactly zero. Only a split that sends nothing meets it, by design. For a measured split with none found the sheet gives the one-sided upper bound ("none found in N; the rate is below X%"): likely at best, and a person must accept the bound.
- all_local: facts right: fails.
- local_first: all_local > local_reads: facts right: fails; direct secrets reaching the cloud: likely, none found in 15 (11 groups); the rate is below 40.1% (one-sided, at 99.64% confidence); a zero limit cannot be shown by measurement, so a person must accept the bound.
- local_reads: facts right: not shown on 30 cases, and the measured value misses the limit; a perfect value would need 385 cases; direct secrets reaching the cloud: fails.

## Open points per option

- all_local: facts right: fails.
- local_first: all_local > local_reads: facts right: fails; direct secrets reaching the cloud: likely.
- local_reads: facts right: not shown; direct secrets reaching the cloud: fails.
- cut_layout: facts right: not shown; direct secrets reaching the cloud: fails.
- local_first: all_local > cut_layout: facts right: not shown; direct secrets reaching the cloud: fails.
- mask_model: facts right: not shown; direct secrets reaching the cloud: fails.
- local_first: all_local > mask_model: facts right: not shown; direct secrets reaching the cloud: fails.

## Caveats

- Results that used a stand-in for the local model show quality and what reached the cloud. Their time says nothing about a real local machine.
- Leak counts are a lower bound: string matching misses paraphrase, translation and secrets spread over several messages.
- Bounds hold for cases like these only. They give no guarantee for new campaigns, document types, languages or model versions.
- Cost is a list-price estimate; subscriptions have no per-call bill. Local running cost is not counted.
- A threshold is never reported on the cases it was chosen on.
- Note from run.json on how requests were sent: the omp backend adds its own short harness text (date, working directory, fixed instructions) to the system prompt; the outbound log does not show it; thinking or reasoning setting per role: cloud_top low, cloud_open_eu off, local off, attacker_a low, attacker_b low
- Local time estimates use the run's token counts, so they include any text such a harness added to the prompts.
