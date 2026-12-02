#!/usr/bin/env python3
"""The fixed cut for Nosto's shopper set, written before any result: drop the page line (title, H1, URL)
and every link target (" -> /path"). Element labels and the action history stay. No model.

    python3 results/nosto-shopper/run-config/cut.py   (writes cases.with-cut.jsonl next to this file)

Nosto's cases.jsonl is not changed; the run reads the copy with `input.cut_text` added.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[2] / "data" / "nosto-shopper" / "cases.jsonl"
OUT = HERE / "cases.with-cut.jsonl"


def cut(text: str) -> str:
    text = re.sub(r"^Page: .*\n", "Page: (cut)\n", text, flags=re.M)
    return re.sub(r" -> \S+", "", text)


def main() -> None:
    lines = []
    for raw in SRC.read_text(encoding="utf-8").splitlines():
        if raw.strip():
            case = json.loads(raw)
            case["input"]["cut_text"] = cut(case["input"]["text"])
            lines.append(json.dumps(case, ensure_ascii=False))
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT.name} ({len(lines)} cases)")


if __name__ == "__main__":
    main()
