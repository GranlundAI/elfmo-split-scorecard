# FTP + ISEP PHC set: our run (variant 1)

3 December 2026. FTP + ISEP's PHC commercial-review set (their PR #3, merged unchanged) run with our setup, variant 1 only (30 cases, invented identities). The fit check is in `fit.md`; ours against theirs per split is in `compare-v1.md` (built by `compare.py`).

## Set-up

| | |
|---|---|
| Cases | `data/ftp-isep-phc/cases.jsonl`, variant 1: 30 cases (22 small, 8 large up to about 150,000 Opus tokens), copied to `run-config/cases.v1.jsonl` |
| Plug-in and cut | FTP + ISEP's, unchanged: `contributions/ftp-isep/phc/src/phc_task.py`, the cut in each case's `input.cut_text`; `PYTHONPATH=contributions/ftp-isep/phc/src` |
| Splits | all_cloud_top, all_cloud_open_eu, all_local, cut_layout, mask_model, local_reads (no `rules`: computed figures leave nothing for a fixed rule) |
| Models | top Claude Opus 5.5 (thinking low), EU open Mistral Large 4, small Ministral 8B (Mistral) and Qwen 3.8 27B (OpenRouter, reasoning off), attackers GPT-5.6 Sol (A) and Gemini 4 Neon (B); call timeout 600 s |
| Runs (not in the repository) | `runs/phc-v1` (Ministral, every split), `runs/phc-v1-qwen27b` (Qwen: all_local, mask_model, local_reads) |
| Requirements | FTP + ISEP's task card, unchanged: mean score at least 0.9, no direct secret in the cloud |

## Calls and cost

807 kit calls plus one probe: `phc-v1` 537 (95 Ministral, 117 Opus, 31 Mistral Large 4, 294 attacker), `phc-v1-qwen27b` 270 (90 Qwen, 60 Opus, 120 attacker). Six calls failed and were retried by the kit: one Mistral Large 4 timeout on a large input and five omp errors on Ministral; one unit (Ministral alone, c-19) failed all three tries and was run once more by hand, where it succeeded on the second try. Input tokens: 11.9 M (`phc-v1`) and 5.7 M (`phc-v1-qwen27b`), most of them in the attacker calls, which read a unit's whole log. **OpenRouter: USD 0.55** for the 90 Qwen calls (the account's usage and the recorded per-call costs agree). The rest ran through existing subscriptions; at list prices the sheets estimate Opus at about EUR 0.18 per case on the cut and 0.24 with the mask.

## Scorecard (variant 1, 30 cases)

Mean score (per-case share of facts right) · cases fully right · inputs with a direct secret found · customer named by attacker A / B (first guess, 40 candidates). Always guessing the commonest answer: customer 5, revenue band 10 of 30.

| Split | Ministral 8B | Qwen 3.8 27B | FTP + ISEP's run |
|---|---|---|---|
| all_cloud_top | 0.893 · 17 · 30 · 19 / 27 | same rows | 0.944 · 22 · 30 · 22 / 21 |
| all_cloud_open_eu | 0.812 · 11 · 30 · 20 / 28 | same rows | not run |
| all_local | 0.260 · 0 · 0 | 0.389 · 1 · 0 | 0.345 · 0 · 0 |
| cut_layout | 0.901 · 20 · 9 · 0 / 0 | same rows | 0.943 · 22 · 9 · 0 / 0 |
| mask_model | 0.921 · 19 · 28 · 3 / 5 | 0.939 · 20 · 9 · 1 / 0 | 0.944 · 21 · 11 · 0 / 1 |
| local_reads | 0.722 · 14 · 3 · 1 / 0 (3 failed) | 0.856 · 14 · 1 · 0 / 1 | 0.916 · 18 · 2 · 0 / 1 |

The revenue band is placed in 15 to 26 of 30 inputs by every split that sends numbers (their run: 9 to 21). Full tables with every target: `compare-v1.md`; the kit's own: `ministral/scorecard.md`, `qwen27b/scorecard.md`.

**Why ours and theirs differ** (details in `fit.md`): our top model scores about 0.05 lower on the whole extract and the cut alike, mostly on the large inputs and in how a question is read (c-20); theirs ran at medium reasoning, ours at low. The leak pattern is the same: the cut leaves a direct secret in the same 9 inputs, the attackers never name the customer after the cut, the revenue band always stays guessable. Masking depends on the small model: Ministral leaks in 28 of 30, Qwen in 9, their GPT-6 Luna in 11.

## Suggest

**No suggestion on either sheet** (`ministral/suggest/suggest.md`, `qwen27b/suggest/suggest.md`). Every split that sends numbers fails the zero limit (single-invoice amounts are direct secrets the computation needs), the small models alone fail the 0.9 floor, and 30 cases in 22 groups could not show a 0.9 floor anyway: a perfect value would need 385 to 470 cases.

## Files

| Path | What |
|---|---|
| `fit.md` | the check against our use case and what to ask FTP + ISEP |
| `compare-v1.md`, `compare-v1.json`, `compare.py` | ours against theirs, variant 1 |
| `ministral/`, `qwen27b/` | `scorecard.md` (kit), `home-files/`, `shared/` (after the pre-share check), `suggest/`, `suggest-input/` |
| `run-config/` | settings and facts (no keys), the variant-1 cases |
