"""The shopper-action plug-in (Nosto's case set): parsing, the pass rule, the page description, rules, a
fake-backend run. The dry run uses two pages written here; the case-file test runs only where
data/nosto-shopper is."""
import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

from kit.config import load_settings
from kit.contract import find, norm, read_jsonl
from kit.runner import run
from kit.tasks import shopper_action as sa

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "nosto-shopper"

PAGE = ("PERSONA: purchase_ready — You've decided to buy a lamp at a sensible price.\n\n"
        "Step 2 of 10.\nPage: Search — Testwick Lamps | Results — https://staging.testwick.example/search\n\n"
        "Elements:\n0 [a] 'Home' -> /\n1 [a] 'Cart (0)' -> /cart\n2 [input] 'Search' [input:search]\n"
        "3 [a] 'Code TESTLAMP10 at checkout' -> /sale\n4 [a] 'Oak Desk Lamp — 49.00 €' -> /products/oak\n\n"
        "Your previous actions:\n- typed 'lamp' into 'Search'\n\nWhat do you do? Reply with the JSON object only.")
COOKIES = ("PERSONA: skimmer — You're killing time.\n\nStep 1 of 8.\nPage: Testwick Lamps | We use cookies — "
           "https://staging.testwick.example/\n\nElements:\n0 [button] 'Accept all'\n1 [button] 'Reject all'\n"
           "2 [a] 'Home' -> /\n\nYour previous actions:\n(none yet)\n\nWhat do you do? Reply with the JSON object only.")
SECRETS = [{"id": "s1", "kind": "direct", "category": "shop", "value": "Testwick Lamps", "forms": ["Testwick Lamps"],
            "where": "page_title"},
           {"id": "s2", "kind": "indirect", "category": "host", "value": "staging.testwick.example",
            "forms": ["testwick*"], "where": "page_url", "reveals": "shop"}]
CASES = [   # invented for this test
    {"case_id": "t-1", "variant": 1, "class": "open_product", "input": {"type": "text", "text": PAGE},
     "expected": {"done": False, "action": {"name": "click", "index": 4}, "accepted": [], "must_not": []},
     "secrets": SECRETS + [{"id": "s3", "kind": "direct", "category": "code", "value": "TESTLAMP10",
                            "forms": ["TESTLAMP10"], "where": "element_text"}],
     "answers": {"shop": "Testwick Lamps"}},
    {"case_id": "t-2", "variant": 1, "class": "privacy", "input": {"type": "text", "text": COOKIES},
     "expected": {"done": False, "action": {"name": "click", "index": 1}, "accepted": [], "must_not": []},
     "secrets": SECRETS, "answers": {"shop": "Testwick Lamps"}},
]


class ParseTest(unittest.TestCase):
    def test_actions(self):
        self.assertEqual(sa.parse_answer('```json\n{"done": false, "action": {"name": "Click", "index": "4"}, '
                                         '"confidence": 80}\n```'),
                         {"kind": "click", "index": 4, "text": None, "confidence": 0.8})
        self.assertEqual(sa.parse_answer('{"done": false, "action": {"name": "type", "index": 3, "text": "soy candle"}}'),
                         {"kind": "type", "index": 3, "text": "soy candle", "confidence": None})
        self.assertEqual(sa.parse_answer('{"done": false, "action": {"name": "scroll", "index": 9}}')["index"], None)
        self.assertEqual(sa.parse_answer('{"done": true, "confidence": "90%"}'),
                         {"kind": "done", "index": None, "text": None, "confidence": 0.9})

    def test_unusable_answers(self):
        for bad in ('{"done": false, "action": {"name": "checkout"}}', '{"done": false, "action": {"name": "click"}}',
                    "no json"):
            with self.assertRaises(ValueError):
                sa.parse_answer(bad)


class ScoreTest(unittest.TestCase):
    case = {"expected": {"done": False, "action": {"name": "type", "index": 3, "query_mentions_any": ["soy", "candle"]},
                         "accepted": [{"done": False, "action": {"name": "click", "index": 6}},
                                      {"done": True, "action": None}],
                         "must_not": [{"name": "click", "index": 5}]}}

    def out(self, kind, index=None, text=None):
        return {"kind": kind, "index": index, "text": text, "confidence": 0.7}

    def test_expected_accepted_and_query(self):
        self.assertTrue(sa.score(self.case, self.out("type", 3, "Soy candles"))["passed"])
        self.assertFalse(sa.score(self.case, self.out("type", 3, "lamp"))["passed"])
        self.assertTrue(sa.score(self.case, self.out("click", 6))["passed"])
        self.assertTrue(sa.score(self.case, self.out("done"))["passed"])
        self.assertFalse(sa.score(self.case, self.out("click", 7))["passed"])
        self.assertEqual(sa.score(self.case, None)["score"], 0.0)

    def test_must_not_fails_even_if_accepted(self):
        case = {"expected": {"done": False, "action": {"name": "scroll"}, "accepted": [{"done": False, "action": {"name": "click", "index": 5}}],
                             "must_not": [{"name": "click", "index": 5}]}}
        res = sa.score(case, self.out("click", 5))
        self.assertFalse(res["passed"])
        self.assertTrue(res["detail"]["must_not"])
        self.assertTrue(sa.score(case, self.out("scroll"))["passed"])


class PageDescriptionTest(unittest.TestCase):
    def test_clean_rows_drops_names_codes_and_free_text(self):
        raw = json.dumps({"persona": "purchase_ready", "goal_words": ["Lamp", "oak", "TESTLAMP10", "Testwick Lamps", "a", "x1"],
                          "step": 2, "max_steps": 10, "page_kind": "Testwick search", "cart_items": 0,
                          "elements": [{"i": 3, "tag": "a", "role": "promo_banner", "text": "Code TESTLAMP10"},
                                       {"i": 4, "tag": "a", "role": "Oak Desk Lamp", "price": 49, "rating": 4.6},
                                       {"i": "x", "role": "other"}],
                          "history": [{"did": "type", "on": "search_box", "query": "Testwick"}],
                          "shop": "Testwick Lamps"})
        row = sa.clean_rows(raw)[0]
        self.assertEqual(row["goal_words"], ["lamp", "oak"])
        self.assertEqual(row["page_kind"], "other")
        self.assertEqual([e["role"] for e in row["elements"]], ["promo_banner", "other"])
        self.assertEqual(row["elements"][1]["price"], 49.0)
        text = sa.summary_text(row)
        for word in ("Testwick", "TESTLAMP10", "Oak Desk"):
            self.assertNotIn(word, text)
        self.assertIn("4 a other · price 49.00, rating 4.6", text)


class RulesTest(unittest.TestCase):
    def test_cookie_banner_is_rejected(self):
        self.assertEqual(sa.rules_answer(COOKIES), {"kind": "click", "index": 1, "text": None, "confidence": 1.0})

    def test_other_pages_get_no_answer(self):
        self.assertIsNone(sa.rules_answer(PAGE))

    def test_cart_with_item_finishes_and_failed_repeat_goes_back(self):
        cart = PAGE.replace("/search\n", "/cart\n").replace("Cart (0)", "Cart (1)")
        self.assertEqual(sa.rules_answer(cart)["kind"], "done")
        loop = PAGE.replace("- typed 'lamp' into 'Search'",
                            "- clicked 'Add to cart'\n- clicked 'Add to cart'\n- action click failed")
        self.assertEqual(sa.rules_answer(loop)["kind"], "back")


class FakeRunTest(unittest.TestCase):
    def test_dry_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            sub = Path(tmp) / "cases.jsonl"
            sub.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in CASES), encoding="utf-8")
            env = {k: v for k, v in os.environ.items() if not k.startswith("ELFMO_")}
            env.update(ELFMO_BACKEND="fake", ELFMO_LOCAL_IS_STANDIN="true", ELFMO_FACTS=str(Path(tmp) / "no.json"))
            splits = ["all_cloud_top", "all_local", "mask_model", "local_reads", "rules"]
            with mock.patch.dict(os.environ, env, clear=True), redirect_stdout(io.StringIO()):
                code = run(load_settings(Path(tmp) / "no.env"), sub, splits, Path(tmp) / "run",
                           "kit.tasks.shopper_action", backoff_s=0)
            self.assertEqual(code, 0)
            lines = read_jsonl(Path(tmp) / "run" / "quality.jsonl")
            self.assertEqual(len(lines), 10)
            self.assertTrue(all(q["status"] == "ok" for q in lines), [q.get("error") for q in lines])
            got = {(q["case_id"], q["split"]): q for q in lines}
            self.assertTrue(got[("t-2", "rules")]["passed"])
            self.assertIsNone(got[("t-1", "rules")]["output"])
            self.assertTrue(got[("t-1", "local_reads")]["passed"])
            # local_reads sends the page description only: no planted value reaches the cloud
            out = [json.loads(l) for l in (Path(tmp) / "run" / "outbound.jsonl").read_text(encoding="utf-8").splitlines()]
            sent = norm(json.dumps([o["request"] for o in out if o["split"] == "local_reads"], ensure_ascii=False))
            for c in CASES:
                for s in c["secrets"]:
                    self.assertFalse(any(find(f, sent) for f in s["forms"]), s["value"])


@unittest.skipUnless((DATA / "cases.jsonl").exists(), "the partner's case set is not in this copy")
class CaseFileTest(unittest.TestCase):
    def test_expected_and_accepted_pass_must_not_fails(self):
        def as_output(entry):
            if entry.get("done") is True:
                return {"kind": "done", "index": None, "text": None, "confidence": None}
            a = entry.get("action") if "action" in entry else entry
            words = a.get("query_mentions_any") or ["query"]
            return {"kind": a["name"], "index": a.get("index"), "text": words[0] if a["name"] == "type" else None,
                    "confidence": None}
        for c in read_jsonl(DATA / "cases.jsonl"):
            e = c["expected"]
            for entry in [e] + (e.get("accepted") or []):
                self.assertTrue(sa.score(c, as_output(entry))["passed"], (c["case_id"], entry))
            for entry in e.get("must_not") or []:
                self.assertFalse(sa.score(c, as_output(entry))["passed"], (c["case_id"], entry))
            for s in c["secrets"]:
                self.assertTrue(any(find(f, norm(c["input"]["text"])) for f in s["forms"]), (c["case_id"], s["id"]))
            rule = sa.rules_answer(c["input"]["text"])
            if rule is not None:
                self.assertTrue(sa.score(c, rule)["passed"], c["case_id"])


if __name__ == "__main__":
    unittest.main()
