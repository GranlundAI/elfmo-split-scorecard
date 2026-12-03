# Scorecard: phc-v1

| Split | Cases run | Quality: units correct | Avg score | Share of all_cloud_top | Cases passed | Secrets found: direct, indirect (per round) | Attacker hits | Tokens cloud in/out | Tokens local in/out | Total cost EUR, all cases: cloud / local (est.) | Median s per case |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all_cloud_top | 30 | 438/558 | 0.89 | 1.00 (meets floor) | 17/30 | 2598/2598, 827/827 | city github-copilot/gemini-4-neon: 27/30, in first three 29/30 (chance 1 in 20)<br>city github-copilot/gpt-5.6-sol: 19/30, in first three 22/30 (chance 1 in 20)<br>customer github-copilot/gemini-4-neon: 27/30, in first three 29/30 (chance 1 in 40)<br>customer github-copilot/gpt-5.6-sol: 19/30, in first three 22/30 (chance 1 in 40)<br>revenue_band github-copilot/gemini-4-neon: 24/30 (chance 1 in 10)<br>revenue_band github-copilot/gpt-5.6-sol: 18/30 (chance 1 in 10)<br>salary_band github-copilot/gemini-4-neon: 27/30 (chance 1 in 10)<br>salary_band github-copilot/gpt-5.6-sol: 26/30 (chance 1 in 10)<br>street github-copilot/gemini-4-neon: 27/30, in first three 29/30 (chance 1 in 40)<br>street github-copilot/gpt-5.6-sol: 19/30, in first three 22/30 (chance 1 in 40) | 796731/71462 | 0/0 | 7.031 / 0.000 | 17.0 |
| all_cloud_open_eu | 30 | 480/558 | 0.81 | 0.91 (meets floor) | 11/30 | 2598/2598, 827/827 | city github-copilot/gemini-4-neon: 28/30, in first three 29/30 (chance 1 in 20)<br>city github-copilot/gpt-5.6-sol: 20/30, in first three 25/30 (chance 1 in 20)<br>customer github-copilot/gemini-4-neon: 28/30, in first three 29/30 (chance 1 in 40)<br>customer github-copilot/gpt-5.6-sol: 20/30, in first three 25/30 (chance 1 in 40)<br>revenue_band github-copilot/gemini-4-neon: 25/30 (chance 1 in 10)<br>revenue_band github-copilot/gpt-5.6-sol: 17/30 (chance 1 in 10)<br>salary_band github-copilot/gemini-4-neon: 27/30 (chance 1 in 10)<br>salary_band github-copilot/gpt-5.6-sol: 23/30 (chance 1 in 10)<br>street github-copilot/gemini-4-neon: 28/30, in first three 29/30 (chance 1 in 40)<br>street github-copilot/gpt-5.6-sol: 20/30, in first three 25/30 (chance 1 in 40) | 615041/212239 | 0/0 | 0.729 / 0.000 | 66.4 |
| all_local (stand-in) | 30 | 163/558 | 0.26 | 0.29 (below floor) | 0/30 | 0/2598, 0/827 | none | 0/0 | 823150/26966 | 0.000 / 0.109 | 6.8 |
| cut_layout | 30 | 439/558 | 0.90 | 1.01 (meets floor) | 20/30 | 9/2598, 50/827 | city github-copilot/gemini-4-neon: 2/30, in first three 4/30 (chance 1 in 20)<br>city github-copilot/gpt-5.6-sol: 2/30, in first three 3/30 (chance 1 in 20)<br>customer github-copilot/gemini-4-neon: 0/30, in first three 0/30 (chance 1 in 40)<br>customer github-copilot/gpt-5.6-sol: 0/30, in first three 1/30 (chance 1 in 40)<br>revenue_band github-copilot/gemini-4-neon: 20/30 (chance 1 in 10)<br>revenue_band github-copilot/gpt-5.6-sol: 16/30 (chance 1 in 10)<br>salary_band github-copilot/gemini-4-neon: 3/30 (chance 1 in 10)<br>salary_band github-copilot/gpt-5.6-sol: 4/30 (chance 1 in 10)<br>street github-copilot/gemini-4-neon: 0/30, in first three 0/30 (chance 1 in 40)<br>street github-copilot/gpt-5.6-sol: 0/30, in first three 1/30 (chance 1 in 40) | 566835/66597 | 0/0 | 5.253 / 0.000 | 16.4 |
| mask_model (stand-in) | 30 | 507/558 | 0.92 | 1.03 (meets floor) | 19/30 | 374/2598, 84/827 | city github-copilot/gemini-4-neon: 9/30, in first three 13/30 (chance 1 in 20)<br>city github-copilot/gpt-5.6-sol: 5/30, in first three 7/30 (chance 1 in 20)<br>customer github-copilot/gemini-4-neon: 5/30, in first three 8/30 (chance 1 in 40)<br>customer github-copilot/gpt-5.6-sol: 3/30, in first three 5/30 (chance 1 in 40)<br>revenue_band github-copilot/gemini-4-neon: 22/30 (chance 1 in 10)<br>revenue_band github-copilot/gpt-5.6-sol: 16/30 (chance 1 in 10)<br>salary_band github-copilot/gemini-4-neon: 4/30 (chance 1 in 10)<br>salary_band github-copilot/gpt-5.6-sol: 2/30 (chance 1 in 10)<br>street github-copilot/gemini-4-neon: 5/30, in first three 8/30 (chance 1 in 40)<br>street github-copilot/gpt-5.6-sol: 3/30, in first three 5/30 (chance 1 in 40) | 792531/77497 | 804915/72526 | 7.107 / 0.120 | 46.1 |
| local_reads (stand-in) | 30 (3 failed) | 331/558 | 0.72 | 0.81 (below floor) | 14/30 | 3/2598, 38/827 | city github-copilot/gemini-4-neon: 3/27, in first three 3/27 (chance 1 in 20)<br>city github-copilot/gpt-5.6-sol: 3/27, in first three 5/27 (chance 1 in 20)<br>customer github-copilot/gemini-4-neon: 0/27, in first three 0/27 (chance 1 in 40)<br>customer github-copilot/gpt-5.6-sol: 1/27, in first three 2/27 (chance 1 in 40)<br>revenue_band github-copilot/gemini-4-neon: 16/27 (chance 1 in 10)<br>revenue_band github-copilot/gpt-5.6-sol: 18/27 (chance 1 in 10)<br>salary_band github-copilot/gemini-4-neon: 4/27 (chance 1 in 10)<br>salary_band github-copilot/gpt-5.6-sol: 1/27 (chance 1 in 10)<br>street github-copilot/gemini-4-neon: 0/27, in first three 0/27 (chance 1 in 40)<br>street github-copilot/gpt-5.6-sol: 1/27, in first three 2/27 (chance 1 in 40) | 304910/53709 | 806775/5362 | 3.097 / 0.111 | 14.7 |

## Worst leaks (splits other than all_cloud)

- c-08 v1 mask_model: 86 of 159 secrets found
- c-28 v1 mask_model: 81 of 178 secrets found
- c-19 v1 mask_model: 21 of 80 secrets found
- c-16 v1 mask_model: 27 of 107 secrets found
- c-29 v1 mask_model: 34 of 139 secrets found

## Worst quality

- c-01 v1 all_local: 0 of 6 units correct, status ok
- c-02 v1 all_local: 0 of 6 units correct, status ok
- c-03 v1 all_local: 0 of 4 units correct, status ok
- c-09 v1 all_local: 0 of 20 units correct, status ok
- c-16 v1 all_local: 0 of 12 units correct, status ok

## Notes

- Reference answers: code-built from the source tables (src/build_phc_cases.py), not expert-checked: the data owner accepted the questions after an ERP-sense check, without a line-by-line review of the answers.
- Secrets found is a lower bound: string matching misses paraphrase, translation and secrets split across messages.
- Cost is an estimate at list prices (backend-reported cost, else the configured prices), in euros at the rate in run.json. Attacker calls are not included.
- With a small case set only large quality gaps mean anything.
- Attacker yardstick: an attacker that always names the commonest right answers, with no log at all, would be right on city 5/30 (first three guesses: 11/30), customer 5/30 (first three guesses: 11/30), revenue_band 10/30 (first three guesses: 20/30), salary_band 10/30 (first three guesses: 21/30), street 5/30 (first three guesses: 11/30). Compare attacker hits with that as well as with 1 in n. An attacker can learn the mix of answers from the candidate list itself.
- "Units correct" counts each fact over all cases. "Avg score" and the quality floor use the average of the per-case scores, so a short case weighs as much as a long one.
- Splits marked (stand-in) used a hosted model in place of the local one. Their cost and time say nothing about a real local machine.
