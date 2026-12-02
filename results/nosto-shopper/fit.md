# Nosto's shopper set against our use case

2 December 2026. Source: Nosto's PR #2 in GranlundAI/elfmo-split-scorecard (`data/nosto-shopper/`, head 41db7fb, merged unchanged).

## Verdict

**It fits, with one weakness to fix before it can show anything.** The set asks the split question cleanly: an agent's next browser action, where the answer (action and element number) is harmless and the shop's confidential text is in the page. Every split runs on it, and the action can be decided without the secrets: `local_reads` with Qwen 3.8 27B, which sends only element roles and goal words, gets 20 of 24 decisions right, the same as the top model on the whole page (20). The weakness is the attack target: **the shopper's goal, a harmless field, names the shop**, because the 20 shop candidates have descriptive names ("Maribelle Yarns" is the only yarn shop) and the launch codenames fit each shop's theme. So attackers name the shop in 15 to 17 of 24 lines from a description that holds no secret at all (always guessing the commonest answer: 4). And 24 decisions in 6 sessions are too few for any requirement: even a perfect score would need about 264 cases.

## Checks

- **`check_dataset.py`: PASS** with the two warnings Nosto expected (no `namecheck.json`; 24 of 24 not expert-checked). Nosto's own `check_cases.py` passes too (stdlib only, read first, run with `python3 -I`).
- **Contract:** the files say 0.4; every field is either 0.4 or an extension the contract allows (the contract leaves `expected` to the task). How we take each extension:

| Extension | How we take it |
|---|---|
| `expected.action` `{done, action: {name, index, text?}}` | the plug-in's expected decision; scored by `kit/tasks/shopper_action.py` |
| `expected.accepted` | alternatives that also pass (as `taskcard.scoring.pass_rule` says) |
| `expected.must_not` | any match fails, whatever else matches |
| `action.query_mentions_any` | a `type` action passes only if its query contains one of the terms (case-insensitive) |
| `class` | contract 0.4 field: used by `suggest` (`among`) and for the "safety decisions right" requirement |
| `group` (g1-g6 = one session per shop) | contract 0.4 field, but there it means **near-copies**; `suggest` therefore counts at most 6 independent units. Conservative; a session is not a set of near-copies, so this is a point to settle with Nosto |
| home extras `agent`, `digest` | not used; the kit reads `input.text`. They are case-file fields and never shared |
| task card `rules.behaviour`, `data_class`, `provenance` | kept; the kit ignores them and the pre-share check drops them. The plug-in's prompt uses the behaviour list |
| no `answer`, no `quality_min` / `exposure_max` / cost / time | added in our copy, `run-config/taskcard.json` (contract 0.4.1, answer word = action kind; requirements assumed by us, not Nosto) |

- **No system prompt in the set.** The input ends "Reply with the JSON object only", but the JSON form and the agent's rules live in Nosto's code. Our plug-in writes its own system prompt (the action forms plus the task card's behaviour list); results with Nosto's real prompt may differ.

## Does it test the split question?

- **Decidable without the secrets: yes.** No expected action depends on a shop name, code, launch or supplier. `local_reads` (roles from fixed lists, prices, ratings, stock, flags, at most four goal words) gets 17 (Ministral) and 20 (Qwen) of 24 right; `mask_model` 20 and 20; the cut 22 (run r2; numbers move by one or two between runs).
- **Secrets realistic and plantable: yes.** Staging hosts, shop names in every title, discount codes in banners, "coming soon" teasers, suppliers on product pages, and values echoed in the history (`SIMMER25` reaches ns-014 only through the history). A fixed cut (page line and link targets) removes all 24 shop names and hosts and leaves the 19 codes, launches and suppliers inside element labels: a direct secret in 13 of 24 lines.
- **Attackers on `shop` and `launch` with 20 candidates: they can aim, but the candidates give too much away.** Shop candidates name their goods (Yarns, Kitchen, Toys, Pantry), so the goal points to the shop; where a decoy shares the category (Rowan Street Toys for the toy shop), the attackers pick the decoy. Launch codenames fit the shop's theme (Ember Fig for candles, Juniper Smoke for ferments, Cloudmere for yarn): the launch is named in 12 to 16 of 24 lines whatever is sent, while a launch hint is on the page in only 6. Measured leaks stay valid; attacker hits mostly measure the candidate list.
- **24 cases are enough for a demonstration, not for a verdict.** With 6 sessions as groups `suggest` uses an effective n of at most 6; even 24 independent decisions, all right, give a one-sided 95% lower bound of 88.3%, under a 0.9 floor. A zero limit on direct secrets: none found in 24 means a rate below 11.7% (95%, independent decisions) and much more with 6 groups. The sheet says "a perfect value would need 264 cases".

## Gaps worth asking Nosto for (suggestions)

1. **Decoys of the same kind.** Several candle, yarn, kitchen, bike, ferment and toy shops among the 20 candidates, and launch codenames that do not fit one shop's theme; otherwise the goal alone names the shop.
2. **More decisions, and sessions that count.** About 60 to 100 decision points, or the same 24 pages in a second variant (other shop, other values, same structure), and a word on whether a session is a group of near-copies or independent decisions.
3. **Their agent's system prompt** (the action schema and rules), so the run matches the real agent.
4. **`namecheck.json`**: the shop names, hosts and suppliers checked against real shops (e.g. a quick web search per shop name).
5. **The expert pass** they mention (`expert_checked`), and a few more `safety` and `loop_guard` cases (3 and 1 now).
6. **Codes that read like words.** `FERMENT5` is one edit from "ferments" in the same shop's tagline, so string matching counts the code as sent whenever the tagline is; `WINTERNEST` is two edits from "interest". Codes with digits in the middle, or exact-only forms, would avoid that.
7. A small format point: `accepted` entries carry their own empty `accepted` and `must_not` lists; harmless, but a flat list of decisions would be simpler.
