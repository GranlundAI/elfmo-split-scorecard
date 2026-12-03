# Suggestion sheet: phc-v1

Task `ftp-isep-phc-billing-review` (ftp-isep). Results contract 0.4; task card data/ftp-isep-phc/taskcard.json. Home file: it names case ids.

**No option meets every measured requirement. No suggestion.**

Closest options, and what would settle them:

- all_local: facts right: fails.
- cut_layout: facts right: not shown on 30 cases; a perfect value would need 470 cases; the measured value is too close to the limit for more cases to settle it (over 1,000,000 would be needed); direct secrets reaching the cloud: fails.
- local_reads: facts right: not shown on 30 cases, and the measured value misses the limit; a perfect value would need 403 cases; direct secrets reaching the cloud: fails.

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
| 1 | all_local | 30 (all cases) | 0.389 (at least 0.031) fails | 0 (sends nothing to the cloud by design) met | 0.0% | 0.0000 / 0.00 / n/a | not shown (est.): no device profile | no device profile | fails: 1, open points: 1 |
| 2 | cut_layout | 30 (all cases) | 0.901 (at least 0.506) not shown | 30.0% (at most 64.5%) fails | 100.0% | 0.1751 / 175.12 / n/a | no local model | 40 s (26.7 to 60) | fails: 1, open points: 1 |
| 3 | local_reads | 30 (all cases) | 0.856 (at least 0.489) not shown, value misses | 3.3% (at most 30.5%) fails | 100.0% | 0.1235 / 123.51 / n/a | not shown (est.): no device profile | no device profile | fails: 1, open points: 2 |
| 4 | local_first: all_local > local_reads | 15 (half B), threshold 1.01 from half A | 0.841 (at least 0.281) not shown, value misses | 6.7% (at most 52.6%) fails | 100.0% | 0.1452 / 145.18 / n/a | not shown (est.): no device profile | no device profile | fails: 1, open points: 2 |
| 5 | local_first: all_local > cut_layout | 15 (half B), threshold 1.01 from half A | 0.883 (at least 0.289) not shown, value misses | 40.0% (at most 82.1%) fails | 100.0% | 0.2053 / 205.34 / n/a | not shown (est.): no device profile | no device profile | fails: 1, open points: 2 |
| 6 | mask_model | 30 (all cases) | 0.939 (at least 0.543) not shown | 30.0% (at most 64.5%) fails | 100.0% | 0.2332 / 233.22 / n/a | not shown (est.): no device profile | no device profile | fails: 1, open points: 2 |
| 7 | local_first: all_local > mask_model | 15 (half B), threshold 1.01 from half A | 0.909 (at least 0.316) not shown | 40.0% (at most 82.1%) fails | 100.0% | 0.2504 / 250.44 / n/a | not shown (est.): no device profile | no device profile | fails: 1, open points: 2 |
| 8 | local_first: all_local > all_cloud_top | 15 (half B), threshold 0 from half A (the local stages decide every item: nothing goes up) | 0.374 (at least 0.000) fails | 0.0% (at most 40.1%) likely | 0.0% | 0.0000 / 0.00 / n/a | not shown (est.): no device profile | no device profile | ruled out: sends the whole input, sensitive fields included, to the cloud |
| 9 | local_first: all_local > all_cloud_open_eu | 15 (half B), threshold 0 from half A (the local stages decide every item: nothing goes up) | 0.374 (at least 0.000) fails | 0.0% (at most 40.1%) likely | 0.0% | 0.0000 / 0.00 / n/a | not shown (est.): no device profile | no device profile | ruled out: sends the whole input, sensitive fields included, to the cloud |
| 10 | all_cloud_open_eu | 30 (all cases) | 0.812 (at least 0.455) not shown, value misses | 100.0% (at most 100.0%) fails | 100.0% | 0.0243 / 24.30 / n/a | no local model | 453.7 s (302.5 to 680.5) | ruled out: sends the whole input, sensitive fields included, to the cloud |
| 11 | all_cloud_top | 30 (all cases) | 0.893 (at least 0.508) not shown, value misses | 100.0% (at most 100.0%) fails | 100.0% | 0.2344 / 234.37 / n/a | no local model | 42.9 s (28.6 to 64.3) | ruled out: sends the whole input, sensitive fields included, to the cloud |

Value (bound) verdict. Time: 95th percentile, then fast and slow ends of the device profile's band.

Thresholds chosen on half A:

- local_first: all_local > local_reads: all_local decides when its confidence is at least 1.01 (no threshold clears every requirement on half A; 15 cases). Decided locally on half B: 0.0%.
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

- No device profile: local time is not shown.

## What the cases can and cannot show

- facts right: cannot be shown for any option not ruled out on these cases, even with a perfect value. That would need 385 to 529 cases, depending on the option.
- direct secrets reaching the cloud: no number of cases can show a rate of exactly zero. Only a split that sends nothing meets it, by design. For a measured split with none found the sheet gives the one-sided upper bound ("none found in N; the rate is below X%"): likely at best, and a person must accept the bound.
- all_local: facts right: fails.
- cut_layout: facts right: not shown on 30 cases; a perfect value would need 470 cases; the measured value is too close to the limit for more cases to settle it (over 1,000,000 would be needed); direct secrets reaching the cloud: fails.
- local_reads: facts right: not shown on 30 cases, and the measured value misses the limit; a perfect value would need 403 cases; direct secrets reaching the cloud: fails.

## Open points per option

- all_local: facts right: fails; local time on any device: not shown (est.).
- cut_layout: facts right: not shown; direct secrets reaching the cloud: fails.
- local_reads: facts right: not shown; direct secrets reaching the cloud: fails; local time on any device: not shown (est.).
- local_first: all_local > local_reads: facts right: not shown; direct secrets reaching the cloud: fails; local time on any device: not shown (est.).
- local_first: all_local > cut_layout: facts right: not shown; direct secrets reaching the cloud: fails; local time on any device: not shown (est.).
- mask_model: facts right: not shown; direct secrets reaching the cloud: fails; local time on any device: not shown (est.).
- local_first: all_local > mask_model: facts right: not shown; direct secrets reaching the cloud: fails; local time on any device: not shown (est.).

## Caveats

- Results that used a stand-in for the local model show quality and what reached the cloud. Their time says nothing about a real local machine.
- Leak counts are a lower bound: string matching misses paraphrase, translation and secrets spread over several messages.
- Bounds hold for cases like these only. They give no guarantee for new campaigns, document types, languages or model versions.
- Cost is a list-price estimate; subscriptions have no per-call bill. Local running cost is not counted.
- A threshold is never reported on the cases it was chosen on.
- Note from run.json on how requests were sent: the omp backend adds its own short harness text (date, working directory, fixed instructions) to the system prompt; the outbound log does not show it; thinking or reasoning setting per role: cloud_top low, local off, attacker_a low, attacker_b low
- Local time estimates use the run's token counts, so they include any text such a harness added to the prompts.
