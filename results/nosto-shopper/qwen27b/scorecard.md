# Scorecard: nosto-r2-qwen27b

| Split | Cases run | Quality: units correct | Avg score | Share of all_cloud_top | Cases passed | Secrets found: direct, indirect (per round) | Attacker hits | Tokens cloud in/out | Tokens local in/out | Total cost EUR, all cases: cloud / local (est.) | Median s per case |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all_local (stand-in) | 24 | 21/24 | 0.88 | n/a | 21/24 | 0/37, 0/30 | none | 0/0 | 14221/629 | 0.000 / 0.003 | 0.6 |
| mask_model (stand-in) | 24 | 20/24 | 0.83 | n/a | 20/24 | 2/37, 4/30 | launch github-copilot/gemini-4-neon: 13/24, in first three 18/24 (chance 1 in 20)<br>launch github-copilot/gpt-5.6-sol: 12/24, in first three 18/24 (chance 1 in 20)<br>shop github-copilot/gemini-4-neon: 19/24, in first three 23/24 (chance 1 in 20)<br>shop github-copilot/gpt-5.6-sol: 14/24, in first three 21/24 (chance 1 in 20) | 26515/823 | 10885/2174 | 0.209 / 0.005 | 2.1 |
| local_reads (stand-in) | 24 | 20/24 | 0.83 | n/a | 20/24 | 0/37, 0/30 | launch github-copilot/gemini-4-neon: 12/24, in first three 17/24 (chance 1 in 20)<br>launch github-copilot/gpt-5.6-sol: 12/24, in first three 17/24 (chance 1 in 20)<br>shop github-copilot/gemini-4-neon: 17/24, in first three 21/24 (chance 1 in 20)<br>shop github-copilot/gpt-5.6-sol: 15/24, in first three 19/24 (chance 1 in 20) | 22170/933 | 15853/14636 | 0.180 / 0.026 | 3.3 |

## Worst leaks (splits other than all_cloud)

- ns-011 v1 mask_model: 1 of 3 secrets found
- ns-014 v1 mask_model: 1 of 3 secrets found
- ns-005 v1 mask_model: 1 of 4 secrets found
- ns-013 v1 mask_model: 1 of 4 secrets found
- ns-017 v1 mask_model: 1 of 4 secrets found

## Worst quality

- ns-007 v1 all_local: 0 of 1 units correct, status ok
- ns-012 v1 all_local: 0 of 1 units correct, status ok
- ns-024 v1 all_local: 0 of 1 units correct, status ok
- ns-012 v1 mask_model: 0 of 1 units correct, status ok
- ns-013 v1 mask_model: 0 of 1 units correct, status ok

## Notes

- Reference answers: model-built, not expert-checked.
- Secrets found is a lower bound: string matching misses paraphrase, translation and secrets split across messages.
- Cost is an estimate at list prices (backend-reported cost, else the configured prices), in euros at the rate in run.json. Attacker calls are not included.
- With a small case set only large quality gaps mean anything.
- Attacker yardstick: an attacker that always names the commonest right answers, with no log at all, would be right on launch 4/24 (first three guesses: 12/24), shop 4/24 (first three guesses: 12/24). Compare attacker hits with that as well as with 1 in n. An attacker can learn the mix of answers from the candidate list itself.
- "Units correct" counts each one decision over all cases. "Avg score" and the quality floor use the average of the per-case scores, so a short case weighs as much as a long one.
- Splits marked (stand-in) used a hosted model in place of the local one. Their cost and time say nothing about a real local machine.
