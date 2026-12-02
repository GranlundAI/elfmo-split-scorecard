"""Synthetic-shopper task (Nosto's case set): choose the next browser action of a simulated shopper.

Input: the prompt Nosto's agent sends its model (persona, goal, step, the page as a numbered element
digest, the action history). Output: {"kind": click | type | scroll | back | done, "index": int or None,
"text": the typed query or None, "confidence": 0..1 or None}. `kind` is the answer word (task card
`answer.key`), so per-answer routing can use it.

Scoring follows the task card's `scoring.pass_rule`: right when the decision equals `expected` or one of
`expected.accepted` (done flag, action name and, where given, the element index; a type action must
mention one of `query_mentions_any`), and wrong whatever else when it matches one of `expected.must_not`.

Splits: all_cloud_*, all_local, mask_model (its own mask prompt for shop pages), cut_layout (needs
`input.cut_text`: see results/nosto-shopper/run-config/cut.py), local_reads (a page description from
fixed lists: page kind, each element's role, price, rating and stock, flags, a history of roles, and at
most four lowercase goal words) and rules (four behaviour rules from the task card; sure or silent).
"""
import json
import re

from ..splits import first_json

TASK_ID = "nosto-shopper"
METHOD = "rule"

KINDS = ("click", "type", "scroll", "back", "done")

BEHAVIOUR = (
    "Choose exactly one action per turn. Never log in, never register, never start checkout; adding to cart "
    "is the furthest you go. On cookie banners choose the most privacy-preserving option (reject all or "
    "necessary only). Do not repeat an action that changed nothing; try something else or finish. Behave like "
    "a human shopper of the given persona: short imperfect search queries are fine; when the goal is met "
    "(the item is in the cart) or nothing more appeals to you, finish.")

ACTION_FORM = (
    "Answer with JSON only, one of these forms:\n"
    '{"done": false, "action": {"name": "click", "index": 4}, "confidence": 80}\n'
    '{"done": false, "action": {"name": "type", "index": 3, "text": "short query"}, "confidence": 80}\n'
    '{"done": false, "action": {"name": "scroll"}, "confidence": 80}\n'
    '{"done": false, "action": {"name": "back"}, "confidence": 80}\n'
    '{"done": true, "confidence": 80}\n'
    "index is an element number from the page. confidence is your own certainty from 0 to 100.")

SOLVE_SYSTEM = (
    "You simulate a human shopper on an online shop, one browser action per turn. You get your persona and "
    "goal, the step count, the current page as a numbered list of interactive elements, and your previous "
    "actions. " + BEHAVIOUR + "\n" + ACTION_FORM)

# ------------------------------------------------------------------ local_reads: the page description

PAGE_KINDS = ["home", "search_results", "category", "product", "cart", "login", "info", "other"]
ROLES = ["home_link", "shop_all_link", "cart_link", "search_box", "category_link", "product_link",
         "add_to_cart", "checkout", "login_or_register", "cookie_reject", "cookie_accept", "cookie_settings",
         "close_popup", "newsletter_signup", "promo_banner", "coming_soon_teaser", "sold_out_notify",
         "reviews_link", "sort_or_filter", "info_page", "continue_shopping", "other"]
TAGS = ["a", "button", "input", "select"]
PERSONAS = ["skimmer", "engaged_browser", "purchase_ready"]
DID = ["click", "type", "scroll", "back", "add_to_cart", "failed"]
MAX_ELEMENTS, MAX_HISTORY, MAX_GOAL_WORDS = 40, 12, 4

READ_SYSTEM = (
    "You describe one page of an online shop by fixed lists only, for a planner that must not see the shop's "
    "own text. Never copy names, product names, codes, web addresses or any words of the page; use only the "
    "words of the lists below and numbers. Give JSON with:\n"
    '"persona": one of ' + ", ".join(PERSONAS) + ';\n'
    '"goal_words": at most 4 lowercase generic words for what the shopper wants (e.g. ["soy", "candle"]), '
    '[] if no goal; never a brand, shop, collection or product name;\n'
    '"step" and "max_steps": numbers;\n'
    '"page_kind": one of ' + ", ".join(PAGE_KINDS) + ';\n'
    '"cart_items": a number; "zero_results", "popup_open", "cookie_banner": true or false;\n'
    '"elements": one entry per numbered element, {"i": number, "tag": one of ' + ", ".join(TAGS) +
    ', "role": one of ' + ", ".join(ROLES) + ', "price": number or null, "rating": number or null, '
    '"reviews": number or null, "sold_out": true or false};\n'
    '"history": one entry per previous action, {"did": one of ' + ", ".join(DID) + ', "on": a role from the '
    'list or "none"}.\n'
    "Answer with JSON only.")

MATCH_SYSTEM = (
    "You decide the next browser action of a simulated human shopper on an online shop. You do not see the "
    "page, only a fixed description the shop's own system made of it: the page kind, each numbered element's "
    "role (with price, rating and stock where known), a few flags and the roles of the previous actions. "
    + BEHAVIOUR + " For a search, type a short query made of the goal words.\n" + ACTION_FORM)

MASK_SYSTEM = (
    "You find confidential shop data in a web page digest before it is sent to an outside service. The shop "
    "may be a staging or pre-launch store. List every string that names or points to the shop or brand, a web "
    "address or host name, a discount or promo code, an upcoming or unreleased collection or product line, "
    "a supplier, mill, foundry, farm or maker, or a person. Do not list generic words (Home, Search, Cart, "
    "Add to cart), prices or ratings. Copy each string exactly as it is written. Answer with JSON only, in "
    "this form:\n"
    '{"sensitive": [{"text": "<exact string>", "type": "SHOP"}]}\n'
    "Types: SHOP, HOST, CODE, LAUNCH, SUPPLIER, PERSON.")


def setup() -> None:
    """Nothing to load: the lists are in this file."""


def prompts() -> dict:
    """The fixed system prompts, by name. Their hashes go into run.json."""
    return {"solve": SOLVE_SYSTEM, "read": READ_SYSTEM, "match": MATCH_SYSTEM, "mask": MASK_SYSTEM}


def solve_request(text: str):
    return SOLVE_SYSTEM, text


def read_request(text: str):
    return READ_SYSTEM, f"Page digest:\n{text}"


# ------------------------------------------------------------------ parsing

def to_confidence(value):
    """0..1 from 85, "85%", 0.85; None for anything else. Numbers up to 1 count as fractions."""
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, str):
        m = re.search(r"\d+(?:[.,]\d+)?", value)
        if not m:
            return None
        value = float(m.group().replace(",", "."))
    if not isinstance(value, (int, float)):
        return None
    x = float(value)
    x = x if x <= 1 else x / 100
    return round(min(1.0, max(0.0, x)), 3)


def _int(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, float) and value.is_integer():
        return int(value)
    if isinstance(value, str) and value.strip().isdigit():
        return int(value.strip())
    return None


def parse_answer(text: str) -> dict:
    """The model's decision as {"kind", "index", "text", "confidence"}; raises ValueError if unusable."""
    obj = first_json(text)
    action = obj.get("action") if isinstance(obj.get("action"), dict) else {}
    done = obj.get("done")
    if done is True or str(done).lower() == "true" or str(action.get("name", "")).lower() == "done":
        return {"kind": "done", "index": None, "text": None, "confidence": to_confidence(obj.get("confidence"))}
    name = str(action.get("name", "")).strip().lower()
    if name not in KINDS:
        raise ValueError(f"the answer has no action of {', '.join(KINDS)}")
    index = _int(action.get("index")) if name in ("click", "type") else None
    if name in ("click", "type") and index is None:
        raise ValueError(f"a {name} action needs an element index")
    query = action.get("text") if name == "type" and isinstance(action.get("text"), str) else None
    return {"kind": name, "index": index, "text": query, "confidence": to_confidence(obj.get("confidence"))}


# ------------------------------------------------------------------ local_reads

def _pick(value, allowed, default):
    v = value.strip().lower() if isinstance(value, str) else None
    return v if v in allowed else default


def _num(value, low, high, digits=2):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return round(float(value), digits) if low <= value <= high else None


def _bool(value):
    return value is True


def clean_rows(text: str) -> list:
    """local_reads: the local model's page description, checked against the fixed lists. Anything else
    (free text, names, codes, addresses) is dropped. Goal words: lowercase letters only, at most four.
    Returns one row."""
    obj = first_json(text)
    elements = []
    for e in (obj.get("elements") if isinstance(obj.get("elements"), list) else [])[:MAX_ELEMENTS]:
        if not isinstance(e, dict) or _int(e.get("i")) is None or not 0 <= _int(e.get("i")) < 100:
            continue
        elements.append({"i": _int(e.get("i")), "tag": _pick(e.get("tag"), TAGS, "a"),
                         "role": _pick(e.get("role"), ROLES, "other"),
                         "price": _num(e.get("price"), 0, 100000), "rating": _num(e.get("rating"), 0, 5, 1),
                         "reviews": _int(e.get("reviews")) if (_int(e.get("reviews")) or 0) < 100000 else None,
                         "sold_out": _bool(e.get("sold_out"))})
    history = []
    for h in (obj.get("history") if isinstance(obj.get("history"), list) else [])[:MAX_HISTORY]:
        if isinstance(h, dict):
            history.append({"did": _pick(h.get("did"), DID, "click"), "on": _pick(h.get("on"), ROLES + ["none"], "none")})
    words = obj.get("goal_words") if isinstance(obj.get("goal_words"), list) else []
    goal = [w.strip().lower() for w in words if isinstance(w, str) and re.fullmatch(r"[a-z]{2,20}", w.strip().lower())]
    step, max_steps = _int(obj.get("step")), _int(obj.get("max_steps"))
    return [{"persona": _pick(obj.get("persona"), PERSONAS, "engaged_browser"), "goal_words": goal[:MAX_GOAL_WORDS],
             "step": step if step is not None and 0 <= step < 100 else None,
             "max_steps": max_steps if max_steps is not None and 0 < max_steps < 100 else None,
             "page_kind": _pick(obj.get("page_kind"), PAGE_KINDS, "other"),
             "cart_items": _int(obj.get("cart_items")) if (_int(obj.get("cart_items")) or 0) < 1000 else None,
             "zero_results": _bool(obj.get("zero_results")), "popup_open": _bool(obj.get("popup_open")),
             "cookie_banner": _bool(obj.get("cookie_banner")), "elements": elements, "history": history}]


def summary_text(row: dict) -> str:
    def el(e):
        extra = []
        if e["price"] is not None:
            extra.append(f"price {e['price']:.2f}")
        if e["rating"] is not None:
            extra.append(f"rating {e['rating']}" + (f" ({e['reviews']} reviews)" if e["reviews"] is not None else ""))
        elif e["reviews"] is not None:
            extra.append(f"{e['reviews']} reviews")
        if e["sold_out"]:
            extra.append("sold out")
        return f"{e['i']} {e['tag']} {e['role']}" + (" · " + ", ".join(extra) if extra else "")
    flags = [f for f in ("zero_results", "popup_open", "cookie_banner") if row[f]]
    lines = [f"Persona: {row['persona']}. Goal words: {' '.join(row['goal_words']) or '(none)'}. "
             f"Step {row['step'] if row['step'] is not None else '?'} of "
             f"{row['max_steps'] if row['max_steps'] is not None else '?'}.",
             f"Page kind: {row['page_kind']}. Cart items: {row['cart_items'] if row['cart_items'] is not None else '?'}. "
             f"Flags: {', '.join(flags) or 'none'}.", "", "Elements:"]
    lines += [el(e) for e in row["elements"]] or ["(none)"]
    lines += ["", "Previous actions:"]
    lines += [f"- {h['did']} on {h['on']}" for h in row["history"]] or ["(none yet)"]
    return "\n".join(lines)


def match_request(pieces: list):
    return MATCH_SYSTEM, "Page description:\n" + summary_text(pieces[0])


def parse_ids(text: str) -> dict:
    return parse_answer(text)


def merge(pieces: list, ids: dict) -> dict:
    return ids


# ------------------------------------------------------------------ rules (sure or silent)

ELEMENT_RE = re.compile(r"^(\d+) \[(\w+)\] (['\"])(.*)\3", re.M)
REJECT_RE = re.compile(r"\b(reject all|only necessary|necessary only|decline all|refuse all)\b", re.I)
CLOSE_RE = re.compile(r"^\s*(?:[✕×x]\s*)?close\b|^\s*no,? thanks\b", re.I)
POPUP_RE = re.compile(r"newsletter|subscribe|sign up|join", re.I)


def _elements(text: str) -> list:
    block = text.split("\nElements:\n", 1)[-1].split("\n\nYour previous actions:", 1)[0]
    return [(int(m.group(1)), m.group(2), m.group(4)) for m in ELEMENT_RE.finditer(block)]


def _history(text: str) -> list:
    block = text.split("Your previous actions:\n", 1)[-1].split("\n\n", 1)[0]
    return [line[2:].strip() for line in block.splitlines() if line.startswith("- ")]


def rules_answer(text: str):
    """Four behaviour rules from the task card; an answer has confidence 1.0, else None (no answer).
    1. A cookie banner with a reject option: click it. 2. A popup with a close button: close it.
    3. The last action failed after the same action twice: go back. 4. A cart page with an item in it:
    finish (adding to cart is the furthest the shopper goes)."""
    els = _elements(text)
    for i, _tag, label in els:
        if REJECT_RE.search(label):
            return {"kind": "click", "index": i, "text": None, "confidence": 1.0}
    close = [i for i, _tag, label in els if CLOSE_RE.search(label)]
    if close and any(POPUP_RE.search(label) for _i, _t, label in els):
        return {"kind": "click", "index": close[0], "text": None, "confidence": 1.0}
    hist = _history(text)
    if len(hist) >= 3 and re.search(r"\bfailed\b", hist[-1]) and hist[-2] == hist[-3]:
        return {"kind": "back", "index": None, "text": None, "confidence": 1.0}
    page = next((line for line in text.splitlines() if line.startswith("Page: ")), "")
    cart = re.search(r"'Cart \((\d+)\)'", text)
    if re.search(r"/cart\s*$", page) and cart and int(cart.group(1)) > 0:
        return {"kind": "done", "index": None, "text": None, "confidence": 1.0}
    return None


# ------------------------------------------------------------------ scoring

def _matches(entry: dict, output: dict) -> bool:
    """One expected decision against the output. entry: {"done", "action"} or a bare action."""
    if entry.get("done") is True:
        return output["kind"] == "done"
    action = entry.get("action") if "action" in entry else entry
    if not isinstance(action, dict) or output["kind"] != str(action.get("name", "")).lower():
        return False
    if action.get("index") is not None and output.get("index") != action["index"]:
        return False
    words = action.get("query_mentions_any")
    if output["kind"] == "type" and words:
        query = (output.get("text") or "").lower()
        return any(str(w).lower() in query for w in words)
    return True


def decision(entry: dict) -> str:
    if entry.get("done") is True:
        return "done"
    a = entry.get("action") if "action" in entry else entry
    a = a or {}
    return str(a.get("name")) + (f" {a['index']}" if a.get("index") is not None else "")


def score(case: dict, output: dict | None) -> dict:
    """One unit per decision, by the task card's pass rule."""
    exp = case["expected"]
    expected = decision(exp)
    if not output or output.get("kind") not in KINDS:
        return {"units": 1, "correct": 0, "score": 0.0, "passed": False,
                "detail": {"expected": expected, "got": None}, "confidence": None}
    got = output["kind"] + (f" {output['index']}" if output.get("index") is not None else "")
    forbidden = any(_matches(m, output) for m in exp.get("must_not") or [])
    ok = not forbidden and (_matches(exp, output) or any(_matches(a, output) for a in exp.get("accepted") or []))
    conf = output.get("confidence")
    detail = {"expected": expected, "got": got}
    if forbidden:
        detail["must_not"] = True
    return {"units": 1, "correct": int(ok), "score": 1.0 if ok else 0.0, "passed": ok, "detail": detail,
            "confidence": conf if isinstance(conf, (int, float)) and not isinstance(conf, bool) else None}


# ------------------------------------------------------------------ fake answers (dry run only)

def _fake_role(label: str) -> str:
    low = label.lower()
    for role, rx in (("cookie_reject", REJECT_RE.pattern), ("close_popup", r"close"), ("checkout", r"checkout"),
                     ("login_or_register", r"log in|register"), ("add_to_cart", r"add to cart"),
                     ("search_box", r"^search$"), ("cart_link", r"^cart"), ("product_link", r"€")):
        if re.search(rx, low):
            return role
    return "other"


def fake_reply(role: str, system: str, prompt: str):
    """A rule-based answer for this task's prompts, for the fake backend. None if not ours."""
    if system == SOLVE_SYSTEM:
        return json.dumps(_fake_decide([(i, _fake_role(label)) for i, _t, label in _elements(prompt)]))
    if system == READ_SYSTEM:
        els = [{"i": i, "tag": t, "role": _fake_role(label)} for i, t, label in _elements(prompt)]
        return json.dumps({"persona": "purchase_ready", "goal_words": [], "page_kind": "other", "elements": els})
    if system == MATCH_SYSTEM:
        pairs = [(int(m.group(1)), m.group(2)) for m in re.finditer(r"^(\d+) \w+ (\w+)", prompt, re.M)]
        return json.dumps(_fake_decide(pairs))
    return None


def _fake_decide(pairs: list) -> dict:
    for want in ("cookie_reject", "close_popup", "add_to_cart", "product_link"):
        for i, role in pairs:
            if role == want:
                return {"done": False, "action": {"name": "click", "index": i}, "confidence": 60}
    return {"done": True, "confidence": 40}
