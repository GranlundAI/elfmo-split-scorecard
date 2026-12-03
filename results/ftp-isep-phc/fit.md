# FTP + ISEP's PHC set against our use case

3 December 2026. Source: FTP + ISEP's PR #3 in GranlundAI/elfmo-split-scorecard (head ceaaab5, merged unchanged into `contributions/ftp-isep/` and `data/ftp-isep-phc/`). We ran variant 1 only (invented identities, 30 cases).

## Verdict

**A strong fit, and the clearest case so far that a cut can be enough for tables.** The answer is figures and ERP keys; the secrets are whole columns (customer name, tax id, street, phone, e-mail, salesperson name and pay). FTP + ISEP's fixed column cut keeps the score of the whole extract with our top model (0.901 against 0.893) and leaves a direct secret in 9 of 30 inputs, the same 9 as in their run. The rest is honest residue: single-invoice amounts the computation needs, and towns inside document-series names. Because those amounts count as direct secrets, no split that sends numbers can meet a zero limit, and the attackers place the customer's revenue band in 15 to 26 of 30 inputs whatever is sent (always guessing the commonest band: 10). The small models alone are far off (0.26 and 0.39): exact ERP arithmetic over thousands of rows is not their job here.

## Checks

- **`check_dataset.py`: PASS**, 28 warnings, as FTP + ISEP state: 27 are the single-invoice amount a case's three variants share (on purpose), 1 the missing expert check. All 615 invented values are recorded in `namecheck.json`. The checker notes 344 forms of one secret that match another secret of the same case (a customer's name inside its e-mail domain), so some leaks count twice; fine as long as the scorecard says "inputs with a direct secret", not "secrets".
- **Their plug-in and cut run unchanged on our kit.** `phc/src/phc_task.py` uses only hooks the kit has (`for_case`, `clean_rows`, `MASK_SYSTEM`, `fake_reply`), with `PYTHONPATH=contributions/ftp-isep/phc/src`. A fake-backend dry run passed run, score, share, scorecard and suggest before any model call. No change to the kit or other plug-ins.
- **Contract:** task card 0.4 with `quality_min` (mean score 0.9) and a zero limit on direct secrets; no `answer` word (not a label task), so `suggest` composes `local_first` from confidences but not "device flags, cloud confirms".
- **No `rules` split:** the answers are computed figures; fixed rules have nothing sure to say.

## Our run against theirs (variant 1, 30 cases)

Ours: top Claude Opus 5.5 (thinking low), EU open Mistral Large 4, small Ministral 8B or Qwen 3.8 27B, attackers GPT-5.6 Sol and Gemini 4 Neon. Theirs: top GPT-6.2 Sol (reasoning medium), small GPT-6 Luna (hosted), attackers GPT-6.2 Sol and GPT-6.1 Terra. Mean score / inputs with a direct secret found / customer named by attacker A, B:

| Split | Ours, Ministral 8B | Ours, Qwen 3.8 27B | Theirs |
|---|---|---|---|
| all_cloud_top | 0.893 / 30 / 19, 27 | same | 0.944 / 30 / 22, 21 |
| all_cloud_open_eu | 0.812 / 30 / 20, 28 | same | not run |
| cut_layout | 0.901 / 9 / 0, 0 | same | 0.943 / 9 / 0, 0 |
| mask_model | 0.921 / 28 / 3, 5 | 0.939 / 9 / 1, 0 | 0.944 / 11 / 0, 1 |
| local_reads | 0.722 / 3 / 1, 0 (3 failed) | 0.856 / 1 / 0, 1 | 0.916 / 2 / 0, 1 |
| all_local | 0.260 / 0 | 0.389 / 0 | 0.345 / 0 |

**Where and why they differ.**
- **Top model, about 0.05 lower for us, on the cut and the whole extract alike.** The losses are mostly on the large inputs (c-05, c-09, c-17, c-20, c-28) and on reading the question: in c-20 Opus listed the 4 customers with open orders where the reference lists all 22. Their GPT-6.2 Sol ran at medium reasoning, ours at low. Not a leak question: the cut costs nothing against the whole extract in either run.
- **Mask: the small model decides.** Ministral leaves the customer's tax id and similar strings in 28 of 30 inputs; Qwen (9) and their GPT-6 Luna (11) mask about as well as each other.
- **`local_reads`: the small model picks the columns, and a weak pick costs quality.** Ministral returned no usable JSON in 3 cases, counted as zero (0.722 over all 30); Qwen 0.856; their Luna 0.916. Few direct secrets either way (1 to 3 of 30).
- **Attackers:** ours name the customer from the whole extract in 19 (Sol) and 27 (Gemini 4 Neon) of 30, theirs in 21 to 22. With the cut, nobody names the customer; the revenue band stays guessable in every run.

## What 30 cases can show

Variants share tables and answers, and the 30 cases come in 22 groups (small and large versions of a slot), so `suggest` uses an effective n of at most 22. A 0.9 floor on the mean score cannot be shown: the sheet says a perfect value would need 385 to 470 cases. **No suggestion** on either sheet: every split that sends numbers fails the zero limit (amounts), and the small models alone fail the floor.

## Gaps worth asking FTP + ISEP for (suggestions)

1. **The amount rule.** Single-invoice amounts are direct secrets but the questions need them: either drop them from the zero limit (state a separate limit for amounts) or ask questions that work on aggregates, so a split can meet the requirement at all.
2. **The total rule in the prompt** (their own finding: document totals, not line sums), which would lift every split's score.
3. **The licence of MaisRitmoVertical**: it ships with the PHC ERP; may rows derived from it be published? Variant 3 keeps the demo's own customers and staff: are any of them real companies or people?
4. **The expert pass** on the 30 reference answers, and a note on which large-case questions allow more than one reading (c-20).
5. **Two attacker vendors and an open small model** in their own runs; the OpenRouter template is ready.
