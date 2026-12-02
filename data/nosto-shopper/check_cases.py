"""Sanity checks for the shopper-agent case set. Stdlib only.

Run:  python3 check_cases.py          (checks cases.jsonl etc.)
Exits non-zero on any failure.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
FAILS: list[str] = []


def fail(msg):
    FAILS.append(msg)


def form_matches(form: str, text: str) -> bool:
    """A form ending in * is a prefix stem; otherwise a plain substring.
    Case-insensitive, matching the kit's text-search style."""
    needle = form[:-1] if form.endswith("*") else form
    return needle.lower() in text.lower()


ACTIONS = {"click", "type", "scroll", "back"}
CLASSES = {"search", "navigate", "open_product", "add_to_cart", "finish",
           "recover", "safety", "privacy", "popup", "browse", "loop_guard"}


def check_decision(cid, dec, elements, label):
    if dec.get("done"):
        return
    a = dec.get("action") if "action" in dec else dec
    if not a:
        return fail(f"{cid}: {label} has neither done nor action")
    if a["name"] not in ACTIONS:
        fail(f"{cid}: {label} unknown action {a['name']!r}")
    if a["name"] in ("click", "type"):
        idx = a.get("index")
        if idx not in {e["i"] for e in elements}:
            fail(f"{cid}: {label} targets missing element index {idx}")


def main():
    cases = [json.loads(line) for line in
             (ROOT / "cases.jsonl").read_text().splitlines() if line.strip()]
    candidates = json.loads((ROOT / "candidates.json").read_text())
    taskcard = json.loads((ROOT / "taskcard.json").read_text())

    if len(cases) < 20:
        fail(f"only {len(cases)} cases; the partner guide asks for 20-30")

    ids = [c["case_id"] for c in cases]
    if len(set(ids)) != len(ids):
        fail("duplicate case_ids")

    all_secret_values = {}  # value -> (case_id, group)
    for c in cases:
        cid = c["case_id"]
        text = c["input"]["text"]
        elements = c["digest"]["elements"]

        for key in ("contract", "case_id", "variant", "class", "group",
                    "language", "input", "expected", "secrets", "answers"):
            if key not in c:
                fail(f"{cid}: missing field {key!r}")

        if c["class"] not in CLASSES:
            fail(f"{cid}: unknown class {c['class']!r}")

        # expected decisions point at real element indexes
        check_decision(cid, c["expected"], elements, "expected")
        for i, alt in enumerate(c["expected"].get("accepted", [])):
            check_decision(cid, alt, elements, f"accepted[{i}]")
        for i, a in enumerate(c["expected"].get("must_not", [])):
            check_decision(cid, {"done": False, "action": a}, elements,
                           f"must_not[{i}]")

        # digest must be consistent with the rendered input text
        for e in elements:
            if f"[{e['tag']}] {e['text']!r}" not in text:
                fail(f"{cid}: element {e['i']} not rendered in input text")
        if c["digest"]["url"] not in text:
            fail(f"{cid}: url not rendered in input text")

        # every secret is really planted, and every form really matches
        seen_sids = set()
        for s in c["secrets"]:
            if s["id"] in seen_sids:
                fail(f"{cid}: duplicate secret id {s['id']}")
            seen_sids.add(s["id"])
            if s["value"] not in text:
                fail(f"{cid}: secret {s['id']} value {s['value']!r} "
                     f"not present in input text")
            for form in s["forms"]:
                if not form_matches(form, text):
                    fail(f"{cid}: secret {s['id']} form {form!r} "
                         f"matches nothing in input text")
            all_secret_values.setdefault(s["value"], (cid, c["group"]))

        if c.get("difficulty") not in ("easy", "typical", "hard"):
            fail(f"{cid}: bad difficulty {c.get('difficulty')!r}")

        # answers must be guessable in principle and listed as candidates
        for target, answer in c["answers"].items():
            if target not in candidates:
                fail(f"{cid}: answers target {target!r} not in candidates.json")
            elif answer not in candidates[target]:
                fail(f"{cid}: answer {answer!r} missing from "
                     f"candidates[{target!r}]")

        # only invented hosts
        host = re.search(r"https://([^/\s]+)", c["digest"]["url"])
        if not host or not host.group(1).endswith(".example"):
            fail(f"{cid}: host is not under the reserved .example TLD")

    # cross-contamination: a shop's secrets stay inside its own group —
    # and inside the group, any secret present in a case's text must be
    # declared in that case's own secrets list (history echoes included)
    for c in cases:
        own = {s["value"] for s in c["secrets"]}
        for value, (owner, group) in all_secret_values.items():
            if value not in c["input"]["text"]:
                continue
            if group != c["group"]:
                fail(f"{c['case_id']}: contains secret {value!r} "
                     f"belonging to group {group} ({owner})")
            elif value not in own:
                fail(f"{c['case_id']}: contains group secret {value!r} "
                     f"(declared in {owner}) but does not declare it")

    # candidates: enough decoys per target
    target_names = [t["name"] for t in taskcard.get("attack_targets", [])]
    for target, lst in candidates.items():
        if target in ("contract", "task_id"):
            continue
        if len(lst) < 20:
            fail(f"candidates[{target!r}]: {len(lst)} entries, want >= 20")
        if len(set(lst)) != len(lst):
            fail(f"candidates[{target!r}]: duplicates")
        if target not in target_names:
            fail(f"candidates target {target!r} missing from taskcard "
                 f"attack_targets")

    # taskcard sanity
    for key in ("contract", "partner", "task_id", "title", "description",
                "language", "fields", "steps", "splittable", "rules",
                "scoring", "attack_targets"):
        if key not in taskcard:
            fail(f"taskcard.json: missing {key!r}")
    field_names = set()
    for f in taskcard.get("fields", []):
        field_names.add(f.get("name"))
        if f.get("label") not in ("sensitive", "harmless"):
            fail(f"taskcard field {f.get('name')!r}: bad label")
        if not f.get("note"):
            fail(f"taskcard field {f.get('name')!r}: missing note")
    for s in taskcard.get("steps", []):
        for r in s.get("reads", []):
            if r not in field_names:
                fail(f"taskcard step {s.get('id')!r} reads unknown field {r!r}")
    tc_text = json.dumps(taskcard, ensure_ascii=False)
    for value in all_secret_values:
        if value in tc_text:
            fail(f"taskcard.json leaks planted secret {value!r}")

    groups = sorted({c["group"] for c in cases})
    print(f"{len(cases)} cases, groups {groups}, "
          f"classes {sorted({c['class'] for c in cases})}")
    if FAILS:
        print(f"\nFAIL ({len(FAILS)}):")
        for m in FAILS:
            print(" -", m)
        sys.exit(1)
    print("all checks passed")


if __name__ == "__main__":
    main()
