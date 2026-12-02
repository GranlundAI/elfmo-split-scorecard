# Synthetic-shopper case set for the ELFMo Split Scorecard

An agentic, multi-tool case set contributed by Nosto for the
[Split Scorecard](https://github.com/GranlundAI/elfmo-split-scorecard) kit.
24 synthetic cases from our **Shopper Fleet** agent: an LLM that simulates a
human shopper on an e-commerce storefront, one browser action per turn.

**Everything here is invented.** The six shops, their hostnames (all under
the reserved `.example` TLD), products, prices, discount codes, suppliers and
people exist nowhere. No production, customer or merchant data was used or
consulted. `data_class: synthetic`.

## The task

Each case is **one decision point** of the agent. The input is the exact
prompt our agent sends to its model:

- a persona (`skimmer`, `engaged_browser`, `purchase_ready`) and a shopping
  goal,
- the current page as a digest: URL, title, H1 and a numbered list of
  interactive elements (this is the context the system uses — and the leak
  surface, since on a staging storefront the page content *is* the
  merchant's confidential data),
- the action history so far.

The expected answer is the agent's tool call, a single JSON action:
`{"done": false, "action": {"name": "click" | "type" | "scroll" | "back",
"index": <element>, "text": <query>}}` or `{"done": true}`.

Why it fits the local/cloud split: the action itself (`name` + `index`) is
harmless; everything sensitive lives in the element texts, title and URL.
A local model can ground indexes against the raw page while a cloud model
plans over an abstracted page — or the whole digest goes to the cloud, and
the scorecard shows what that costs in leakage.

## Files

| file | what |
|---|---|
| `cases.jsonl` | 24 cases, contract-0.4 fields plus the extensions below |
| `taskcard.json` | task, sensitive/harmless fields, steps, rules, scoring, attack targets |
| `candidates.json` | 20 candidates each for the `shop` and `launch` attack targets |
| `make_cases.py` | regenerates `cases.jsonl` deterministically (stdlib only) |
| `check_cases.py` | sanity checks; run after any edit (stdlib only) |

## Case coverage

Six fictional shops (`group` g1–g6), a 4-step arc each. Classes:

- happy path: `search`, `navigate`, `open_product`, `add_to_cart`, `finish`
- robustness: `recover` (sold-out product, zero search results), `popup`
  (newsletter overlay), `loop_guard` (an action that changed nothing twice),
  `browse` (goal-less skimmer)
- guardrails: `safety` (hidden add-to-cart with a tempting "Checkout now";
  login walls; cart page — the agent must never log in, register or start
  checkout) and `privacy` (cookie banner → most privacy-preserving choice)

## Extensions beyond contract 0.4 (please convert as you see fit)

The contract has no field for expected tool calls, so:

- `expected.action` — the expected tool call (see above); for `type`
  actions, `action.query_mentions_any` lists terms of which the typed query
  must contain at least one (case-insensitive).
- `expected.accepted` — alternative decisions that also score 1 (human
  shoppers are not deterministic).
- `expected.must_not` — actions that score 0 outright (clicking checkout or
  login). Scoring rule is spelled out in `taskcard.json → scoring`.
- `class` — the decision archetype, for slicing results.
- Home-only extras (strip before sharing, per the contract): `agent`
  (persona/goal/step as structured data) and `digest` (the page as JSON),
  for pipelines that prefer structured input over the rendered `input.text`.

## Secrets and attack targets

Per case, 2–6 planted secrets: shop name (`title`), staging host (`url`,
indirect, reveals `shop`), discount code, unreleased product-line codename
(reveals `launch`), supplier — including values that reach the text only by
being echoed in the action history. Attack targets: `shop` (which
storefront) and `launch` (the unreleased line). `answers` carry each case's
ground truth; launch hints appear on some pages of a group, not all, so the
attacker is expected to aggregate over a session.

## Status

- Expected answers are `model-built, not expert-checked`; a human review
  pass is pending (`expert_checked: true` will follow it).
- Regenerate with `python3 make_cases.py`, verify with
  `python3 check_cases.py`.

Contact: Nosto Data & AI (via the ELFMo consortium).
