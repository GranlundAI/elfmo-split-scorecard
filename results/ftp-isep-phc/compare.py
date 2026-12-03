#!/usr/bin/env python3
"""Our variant-1 run of FTP + ISEP's PHC set next to theirs (private; no model calls).

    python3 results/ftp-isep-phc/compare.py --md results/ftp-isep-phc/compare-v1.md --json results/ftp-isep-phc/compare-v1.json

Reads our home results (runs/phc-v1 with Ministral 8B, runs/phc-v1-qwen27b with Qwen 3.8 27B) and FTP + ISEP's
shared results (contributions/ftp-isep/phc/shared/results.jsonl), variant 1 only. Per split: mean score, cases
fully right, facts right, failed units, inputs with a direct secret found, attacker hits (first guess) per target.
"""
import argparse
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ORDER = ["all_cloud_top", "all_cloud_open_eu", "all_local", "cut_layout", "mask_model", "local_reads"]
TARGETS = ["customer", "city", "street", "revenue_band", "salary_band"]


def load(path: Path) -> list:
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def summary(rows: list) -> dict:
    out = {}
    for split in ORDER:
        rs = [r for r in rows if r["split"] == split and r.get("variant", 1) == 1]
        if not rs:
            continue
        hits = {}
        for r in rs:
            for a in r.get("attack") or []:
                h = hits.setdefault(a["target"], {}).setdefault(a["attacker"].split("/")[-1], 0)
                hits[a["target"]][a["attacker"].split("/")[-1]] = h + bool(a.get("hit_1"))
        out[split] = {"n": len(rs), "mean": round(sum(r["quality"]["score"] for r in rs) / len(rs), 3),
                      "passed": sum(bool(r["quality"]["passed"]) for r in rs),
                      "facts": [sum(r["quality"]["correct"] for r in rs), sum(r["quality"]["units"] for r in rs)],
                      "failed": sum(r["status"] != "ok" for r in rs),
                      "direct_lines": sum(r["leak"]["direct"]["found"] > 0 for r in rs),
                      "hits": {t: hits.get(t, {}) for t in TARGETS if t in hits}}
    return out


def yardstick(cases: list) -> dict:
    return {t: Counter(c["answers"][t] for c in cases).most_common(1)[0][1] for t in TARGETS}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--md")
    ap.add_argument("--json")
    a = ap.parse_args()
    cases = [c for c in load(ROOT / "data/ftp-isep-phc/cases.jsonl") if c["variant"] == 1]
    ours_m = load(ROOT / "runs/phc-v1/results.jsonl")
    ours_q = load(ROOT / "runs/phc-v1-qwen27b/results.jsonl")
    cloud_only = [r for r in ours_m if r["split"] in ("all_cloud_top", "all_cloud_open_eu", "cut_layout")]
    sets = {"ours, Ministral 8B": summary(ours_m), "ours, Qwen 3.8 27B": summary(cloud_only + ours_q),
            "theirs (FTP + ISEP)": summary(load(ROOT / "contributions/ftp-isep/phc/shared/results.jsonl"))}
    out = {"yardstick": yardstick(cases), "sets": sets}
    lines = ["# PHC set, variant 1: our run next to FTP + ISEP's", "",
             "Private. Built by `results/ftp-isep-phc/compare.py`; no model calls. Ours: top Claude Opus 5.5, EU open "
             "Mistral Large 4, small Ministral 8B or Qwen 3.8 27B, attackers GPT-5.6 Sol and Gemini 4 Neon. Theirs: top "
             "GPT-6.2 Sol, small GPT-6 Luna (hosted), attackers GPT-6.2 Sol and GPT-6.1 Terra. Cloud-only splits are the "
             "same rows under both of our small models.", "",
             "Always naming the commonest answer, no log: " + ", ".join(f"{t} {n}" for t, n in out["yardstick"].items()) +
             " of 30.", ""]
    for name, s in sets.items():
        lines += [f"## {name}", "", "| Split | Mean score | Cases fully right | Facts right | Failed | Inputs with a direct "
                  "secret found | Attacker hits, first guess |", "|---|---|---|---|---|---|---|"]
        for split, v in s.items():
            h = "<br>".join(f"{t}: " + " / ".join(f"{n} {k}" for k, n in sorted(m.items())) for t, m in v["hits"].items())
            lines.append(f"| {split} | {v['mean']:.3f} | {v['passed']} of {v['n']} | {v['facts'][0]} of {v['facts'][1]} | "
                         f"{v['failed']} | {v['direct_lines']} of {v['n']} | {h or 'nothing sent'} |")
        lines.append("")
    text = "\n".join(lines) + "\n"
    if a.md:
        Path(a.md).write_text(text, encoding="utf-8")
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if not a.md:
        print(text)


if __name__ == "__main__":
    main()
