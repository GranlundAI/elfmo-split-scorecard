# Scorecard: phc-v1-qwen27b

| Split | Cases run | Quality: units correct | Avg score | Share of all_cloud_top | Cases passed | Secrets found: direct, indirect (per round) | Attacker hits | Tokens cloud in/out | Tokens local in/out | Total cost EUR, all cases: cloud / local (est.) | Median s per case |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all_local (stand-in) | 30 | 234/558 | 0.39 | n/a | 1/30 | 0/2598, 0/827 | none | 0/0 | 784240/23059 | 0.000 / 0.172 | 3.7 |
| mask_model (stand-in) | 30 | 514/558 | 0.94 | n/a | 20/30 | 9/2598, 0/827 | city github-copilot/gemini-4-neon: 3/30, in first three 6/30 (chance 1 in 20)<br>city github-copilot/gpt-5.6-sol: 4/30, in first three 5/30 (chance 1 in 20)<br>customer github-copilot/gemini-4-neon: 0/30, in first three 1/30 (chance 1 in 40)<br>customer github-copilot/gpt-5.6-sol: 1/30, in first three 1/30 (chance 1 in 40)<br>revenue_band github-copilot/gemini-4-neon: 26/30 (chance 1 in 10)<br>revenue_band github-copilot/gpt-5.6-sol: 19/30 (chance 1 in 10)<br>salary_band github-copilot/gemini-4-neon: 4/30 (chance 1 in 10)<br>salary_band github-copilot/gpt-5.6-sol: 2/30 (chance 1 in 10)<br>street github-copilot/gemini-4-neon: 0/30, in first three 1/30 (chance 1 in 40)<br>street github-copilot/gpt-5.6-sol: 1/30, in first three 1/30 (chance 1 in 40) | 796156/70052 | 765229/85457 | 6.996 / 0.242 | 31.8 |
| local_reads (stand-in) | 30 | 417/558 | 0.86 | n/a | 14/30 | 1/2598, 24/827 | city github-copilot/gemini-4-neon: 2/30, in first three 4/30 (chance 1 in 20)<br>city github-copilot/gpt-5.6-sol: 1/30, in first three 2/30 (chance 1 in 20)<br>customer github-copilot/gemini-4-neon: 1/30, in first three 1/30 (chance 1 in 40)<br>customer github-copilot/gpt-5.6-sol: 0/30, in first three 1/30 (chance 1 in 40)<br>revenue_band github-copilot/gemini-4-neon: 17/30 (chance 1 in 10)<br>revenue_band github-copilot/gpt-5.6-sol: 15/30 (chance 1 in 10)<br>salary_band github-copilot/gemini-4-neon: 4/30 (chance 1 in 10)<br>salary_band github-copilot/gpt-5.6-sol: 2/30 (chance 1 in 10)<br>street github-copilot/gemini-4-neon: 1/30, in first three 1/30 (chance 1 in 40)<br>street github-copilot/gpt-5.6-sol: 0/30, in first three 1/30 (chance 1 in 40) | 341179/72847 | 767389/4722 | 3.705 / 0.092 | 17.9 |

## Worst leaks (splits other than all_cloud)

- c-02 v1 local_reads: 7 of 167 secrets found
- c-16 v1 local_reads: 4 of 107 secrets found
- c-17 v1 local_reads: 6 of 161 secrets found
- c-29 v1 local_reads: 4 of 139 secrets found
- c-28 v1 local_reads: 4 of 178 secrets found

## Worst quality

- c-02 v1 all_local: 0 of 6 units correct, status ok
- c-03 v1 all_local: 0 of 4 units correct, status ok
- c-10 v1 all_local: 0 of 18 units correct, status ok
- c-28 v1 all_local: 1 of 25 units correct, status ok
- c-23 v1 all_local: 1 of 11 units correct, status ok

## Notes

- Reference answers: code-built from the source tables (src/build_phc_cases.py), not expert-checked: the data owner accepted the questions after an ERP-sense check, without a line-by-line review of the answers.
- Secrets found is a lower bound: string matching misses paraphrase, translation and secrets split across messages.
- Cost is an estimate at list prices (backend-reported cost, else the configured prices), in euros at the rate in run.json. Attacker calls are not included.
- With a small case set only large quality gaps mean anything.
- Attacker yardstick: an attacker that always names the commonest right answers, with no log at all, would be right on city 5/30 (first three guesses: 11/30), customer 5/30 (first three guesses: 11/30), revenue_band 10/30 (first three guesses: 20/30), salary_band 10/30 (first three guesses: 21/30), street 5/30 (first three guesses: 11/30). Compare attacker hits with that as well as with 1 in n. An attacker can learn the mix of answers from the candidate list itself.
- "Units correct" counts each fact over all cases. "Avg score" and the quality floor use the average of the per-case scores, so a short case weighs as much as a long one.
- Splits marked (stand-in) used a hosted model in place of the local one. Their cost and time say nothing about a real local machine.
