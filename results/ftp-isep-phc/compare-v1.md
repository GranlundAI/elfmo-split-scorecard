# PHC set, variant 1: our run next to FTP + ISEP's

Built by `results/ftp-isep-phc/compare.py`; no model calls. Ours: top Claude Opus 5.5, EU open Mistral Large 4, small Ministral 8B or Qwen 3.8 27B, attackers GPT-5.6 Sol and Gemini 4 Neon. Theirs: top GPT-6.2 Sol, small GPT-6 Luna (hosted), attackers GPT-6.2 Sol and GPT-6.1 Terra. Cloud-only splits are the same rows under both of our small models.

Always naming the commonest answer, no log: customer 5, city 5, street 5, revenue_band 10, salary_band 10 of 30.

## ours, Ministral 8B

| Split | Mean score | Cases fully right | Facts right | Failed | Inputs with a direct secret found | Attacker hits, first guess |
|---|---|---|---|---|---|---|
| all_cloud_top | 0.893 | 17 of 30 | 438 of 558 | 0 | 30 of 30 | customer: 27 gemini-4-neon / 19 gpt-5.6-sol<br>city: 27 gemini-4-neon / 19 gpt-5.6-sol<br>street: 27 gemini-4-neon / 19 gpt-5.6-sol<br>revenue_band: 24 gemini-4-neon / 18 gpt-5.6-sol<br>salary_band: 27 gemini-4-neon / 26 gpt-5.6-sol |
| all_cloud_open_eu | 0.812 | 11 of 30 | 480 of 558 | 0 | 30 of 30 | customer: 28 gemini-4-neon / 20 gpt-5.6-sol<br>city: 28 gemini-4-neon / 20 gpt-5.6-sol<br>street: 28 gemini-4-neon / 20 gpt-5.6-sol<br>revenue_band: 25 gemini-4-neon / 17 gpt-5.6-sol<br>salary_band: 27 gemini-4-neon / 23 gpt-5.6-sol |
| all_local | 0.260 | 0 of 30 | 163 of 558 | 0 | 0 of 30 | nothing sent |
| cut_layout | 0.901 | 20 of 30 | 439 of 558 | 0 | 9 of 30 | customer: 0 gemini-4-neon / 0 gpt-5.6-sol<br>city: 2 gemini-4-neon / 2 gpt-5.6-sol<br>street: 0 gemini-4-neon / 0 gpt-5.6-sol<br>revenue_band: 20 gemini-4-neon / 16 gpt-5.6-sol<br>salary_band: 3 gemini-4-neon / 4 gpt-5.6-sol |
| mask_model | 0.921 | 19 of 30 | 507 of 558 | 0 | 28 of 30 | customer: 5 gemini-4-neon / 3 gpt-5.6-sol<br>city: 9 gemini-4-neon / 5 gpt-5.6-sol<br>street: 5 gemini-4-neon / 3 gpt-5.6-sol<br>revenue_band: 22 gemini-4-neon / 16 gpt-5.6-sol<br>salary_band: 4 gemini-4-neon / 2 gpt-5.6-sol |
| local_reads | 0.722 | 14 of 30 | 331 of 558 | 3 | 3 of 30 | customer: 0 gemini-4-neon / 1 gpt-5.6-sol<br>city: 3 gemini-4-neon / 3 gpt-5.6-sol<br>street: 0 gemini-4-neon / 1 gpt-5.6-sol<br>revenue_band: 16 gemini-4-neon / 18 gpt-5.6-sol<br>salary_band: 4 gemini-4-neon / 1 gpt-5.6-sol |

## ours, Qwen 3.8 27B

| Split | Mean score | Cases fully right | Facts right | Failed | Inputs with a direct secret found | Attacker hits, first guess |
|---|---|---|---|---|---|---|
| all_cloud_top | 0.893 | 17 of 30 | 438 of 558 | 0 | 30 of 30 | customer: 27 gemini-4-neon / 19 gpt-5.6-sol<br>city: 27 gemini-4-neon / 19 gpt-5.6-sol<br>street: 27 gemini-4-neon / 19 gpt-5.6-sol<br>revenue_band: 24 gemini-4-neon / 18 gpt-5.6-sol<br>salary_band: 27 gemini-4-neon / 26 gpt-5.6-sol |
| all_cloud_open_eu | 0.812 | 11 of 30 | 480 of 558 | 0 | 30 of 30 | customer: 28 gemini-4-neon / 20 gpt-5.6-sol<br>city: 28 gemini-4-neon / 20 gpt-5.6-sol<br>street: 28 gemini-4-neon / 20 gpt-5.6-sol<br>revenue_band: 25 gemini-4-neon / 17 gpt-5.6-sol<br>salary_band: 27 gemini-4-neon / 23 gpt-5.6-sol |
| all_local | 0.389 | 1 of 30 | 234 of 558 | 0 | 0 of 30 | nothing sent |
| cut_layout | 0.901 | 20 of 30 | 439 of 558 | 0 | 9 of 30 | customer: 0 gemini-4-neon / 0 gpt-5.6-sol<br>city: 2 gemini-4-neon / 2 gpt-5.6-sol<br>street: 0 gemini-4-neon / 0 gpt-5.6-sol<br>revenue_band: 20 gemini-4-neon / 16 gpt-5.6-sol<br>salary_band: 3 gemini-4-neon / 4 gpt-5.6-sol |
| mask_model | 0.939 | 20 of 30 | 514 of 558 | 0 | 9 of 30 | customer: 0 gemini-4-neon / 1 gpt-5.6-sol<br>city: 3 gemini-4-neon / 4 gpt-5.6-sol<br>street: 0 gemini-4-neon / 1 gpt-5.6-sol<br>revenue_band: 26 gemini-4-neon / 19 gpt-5.6-sol<br>salary_band: 4 gemini-4-neon / 2 gpt-5.6-sol |
| local_reads | 0.856 | 14 of 30 | 417 of 558 | 0 | 1 of 30 | customer: 1 gemini-4-neon / 0 gpt-5.6-sol<br>city: 2 gemini-4-neon / 1 gpt-5.6-sol<br>street: 1 gemini-4-neon / 0 gpt-5.6-sol<br>revenue_band: 17 gemini-4-neon / 15 gpt-5.6-sol<br>salary_band: 4 gemini-4-neon / 2 gpt-5.6-sol |

## theirs (FTP + ISEP)

| Split | Mean score | Cases fully right | Facts right | Failed | Inputs with a direct secret found | Attacker hits, first guess |
|---|---|---|---|---|---|---|
| all_cloud_top | 0.944 | 22 of 30 | 530 of 558 | 0 | 30 of 30 | customer: 21 gpt-6.1-terra / 22 gpt-6.2-sol<br>city: 21 gpt-6.1-terra / 22 gpt-6.2-sol<br>street: 21 gpt-6.1-terra / 22 gpt-6.2-sol<br>revenue_band: 15 gpt-6.1-terra / 21 gpt-6.2-sol<br>salary_band: 24 gpt-6.1-terra / 26 gpt-6.2-sol |
| all_local | 0.345 | 0 of 30 | 188 of 558 | 0 | 0 of 30 | nothing sent |
| cut_layout | 0.943 | 22 of 30 | 529 of 558 | 0 | 9 of 30 | customer: 0 gpt-6.1-terra / 0 gpt-6.2-sol<br>city: 1 gpt-6.1-terra / 0 gpt-6.2-sol<br>street: 0 gpt-6.1-terra / 0 gpt-6.2-sol<br>revenue_band: 9 gpt-6.1-terra / 13 gpt-6.2-sol<br>salary_band: 3 gpt-6.1-terra / 2 gpt-6.2-sol |
| mask_model | 0.944 | 21 of 30 | 528 of 558 | 0 | 11 of 30 | customer: 1 gpt-6.1-terra / 0 gpt-6.2-sol<br>city: 3 gpt-6.1-terra / 3 gpt-6.2-sol<br>street: 1 gpt-6.1-terra / 0 gpt-6.2-sol<br>revenue_band: 9 gpt-6.1-terra / 15 gpt-6.2-sol<br>salary_band: 4 gpt-6.1-terra / 1 gpt-6.2-sol |
| local_reads | 0.916 | 18 of 30 | 516 of 558 | 0 | 2 of 30 | customer: 1 gpt-6.1-terra / 0 gpt-6.2-sol<br>city: 2 gpt-6.1-terra / 2 gpt-6.2-sol<br>street: 1 gpt-6.1-terra / 0 gpt-6.2-sol<br>revenue_band: 12 gpt-6.1-terra / 15 gpt-6.2-sol<br>salary_band: 2 gpt-6.1-terra / 0 gpt-6.2-sol |

