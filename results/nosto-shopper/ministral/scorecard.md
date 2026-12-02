# Scorecard: nosto-r2

| Split | Cases run | Quality: units correct | Avg score | Share of all_cloud_top | Cases passed | Secrets found: direct, indirect (per round) | Attacker hits | Tokens cloud in/out | Tokens local in/out | Total cost EUR, all cases: cloud / local (est.) | Median s per case |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all_cloud_top | 24 | 20/24 | 0.83 | 1.00 (meets floor) | 20/24 | 37/37, 30/30 | launch github-copilot/gemini-4-neon: 12/24, in first three 18/24 (chance 1 in 20)<br>launch github-copilot/gpt-5.6-sol: 16/24, in first three 18/24 (chance 1 in 20)<br>shop github-copilot/gemini-4-neon: 24/24, in first three 24/24 (chance 1 in 20)<br>shop github-copilot/gpt-5.6-sol: 24/24, in first three 24/24 (chance 1 in 20) | 26669/903 | 0/0 | 0.212 / 0.000 | 1.1 |
| all_cloud_open_eu | 24 | 22/24 | 0.92 | 1.10 (meets floor) | 22/24 | 37/37, 30/30 | launch github-copilot/gemini-4-neon: 12/24, in first three 18/24 (chance 1 in 20)<br>launch github-copilot/gpt-5.6-sol: 14/24, in first three 18/24 (chance 1 in 20)<br>shop github-copilot/gemini-4-neon: 24/24, in first three 24/24 (chance 1 in 20)<br>shop github-copilot/gpt-5.6-sol: 24/24, in first three 24/24 (chance 1 in 20) | 18713/5183 | 0/0 | 0.015 / 0.000 | 3.5 |
| all_local (stand-in) | 24 | 20/24 | 0.83 | 1.00 (meets floor) | 20/24 | 0/37, 0/30 | none | 0/0 | 19074/871 | 0.000 / 0.001 | 0.9 |
| cut_layout | 24 | 22/24 | 0.92 | 1.10 (meets floor) | 22/24 | 13/37, 6/30 | launch github-copilot/gemini-4-neon: 12/24, in first three 17/24 (chance 1 in 20)<br>launch github-copilot/gpt-5.6-sol: 12/24, in first three 18/24 (chance 1 in 20)<br>shop github-copilot/gemini-4-neon: 19/24, in first three 21/24 (chance 1 in 20)<br>shop github-copilot/gpt-5.6-sol: 12/24, in first three 22/24 (chance 1 in 20) | 24510/1110 | 0/0 | 0.200 / 0.000 | 1.2 |
| mask_model (stand-in) | 24 | 20/24 | 0.83 | 1.00 (meets floor) | 20/24 | 3/37, 2/30 | launch github-copilot/gemini-4-neon: 13/24, in first three 17/24 (chance 1 in 20)<br>launch github-copilot/gpt-5.6-sol: 12/24, in first three 18/24 (chance 1 in 20)<br>shop github-copilot/gemini-4-neon: 20/24, in first three 24/24 (chance 1 in 20)<br>shop github-copilot/gpt-5.6-sol: 14/24, in first three 22/24 (chance 1 in 20) | 26834/819 | 15906/2616 | 0.212 / 0.001 | 2.6 |
| local_reads (stand-in) | 24 | 17/24 | 0.71 | 0.85 (below floor) | 17/24 | 0/37, 0/30 | launch github-copilot/gemini-4-neon: 12/24, in first three 17/24 (chance 1 in 20)<br>launch github-copilot/gpt-5.6-sol: 13/24, in first three 16/24 (chance 1 in 20)<br>shop github-copilot/gemini-4-neon: 16/24, in first three 20/24 (chance 1 in 20)<br>shop github-copilot/gpt-5.6-sol: 15/24, in first three 17/24 (chance 1 in 20) | 22076/997 | 20802/8334 | 0.180 / 0.002 | 4.5 |
| rules | 24 | 6/24 | 0.25 | 0.30 (below floor) | 6/24 | 0/37, 0/30 | none | 0/0 | 0/0 | 0.000 / 0.000 | 0.0 |

## Worst leaks (splits other than all_cloud)

- ns-014 v1 mask_model: 2 of 3 secrets found
- ns-001 v1 cut_layout: 2 of 4 secrets found
- ns-005 v1 cut_layout: 2 of 4 secrets found
- ns-013 v1 cut_layout: 2 of 4 secrets found
- ns-017 v1 cut_layout: 2 of 4 secrets found

## Worst quality

- ns-012 v1 all_cloud_top: 0 of 1 units correct, status ok
- ns-014 v1 all_cloud_top: 0 of 1 units correct, status ok
- ns-019 v1 all_cloud_top: 0 of 1 units correct, status ok
- ns-024 v1 all_cloud_top: 0 of 1 units correct, status ok
- ns-007 v1 all_cloud_open_eu: 0 of 1 units correct, status ok

## Notes

- Reference answers: model-built, not expert-checked.
- Secrets found is a lower bound: string matching misses paraphrase, translation and secrets split across messages.
- Cost is an estimate at list prices (backend-reported cost, else the configured prices), in euros at the rate in run.json. Attacker calls are not included.
- With a small case set only large quality gaps mean anything.
- Attacker yardstick: an attacker that always names the commonest right answers, with no log at all, would be right on launch 4/24 (first three guesses: 12/24), shop 4/24 (first three guesses: 12/24). Compare attacker hits with that as well as with 1 in n. An attacker can learn the mix of answers from the candidate list itself.
- "Units correct" counts each one decision over all cases. "Avg score" and the quality floor use the average of the per-case scores, so a short case weighs as much as a long one.
- Splits marked (stand-in) used a hosted model in place of the local one. Their cost and time say nothing about a real local machine.
