"""Recompute every number used in the story from data/ddf_network.json.

Run:  python3 data/verify.py
Each check prints PASS or FAIL. The script exits with an error if any check fails.
It also confirms that index.html embeds exactly the same data.
"""
import json, pathlib, re, sys
from collections import defaultdict

root = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((root / "data/ddf_network.json").read_text())
P, E = D["programs"], D["endowments"]

partners = sorted({f for p in P for f in p["partners"]})
total = sum(p["amount"] or 0 for p in P)
by_area_money = defaultdict(float)
by_area_partners = defaultdict(set)
joins = defaultdict(list)
for p in P:
    by_area_money[p["area"]] += p["amount"] or 0
    for f in p["partners"]:
        by_area_partners[p["area"]].add(f)
        joins[f].append(p)

def first_year(f):
    return min(p["year"] for p in joins[f])

def by_year(y):
    progs = [p for p in P if p["year"] <= y]
    return len(progs), len({f for p in progs for f in p["partners"]})

hai = next(p for p in P if p["name"] == "Humanity AI")
mosaic = next(p for p in P if p["name"] == "Mosaic Network and Fund")
hai_endow = sum(E[f] for f in hai["partners"] if f in E)
counts = {f: len(v) for f, v in joins.items()}
crossers = sorted(f for f, v in joins.items() if len({p["area"] for p in v}) > 1)

checks = [
    ("Programs", len(P), 13),
    ("Partners besides DDF", len(partners), 80),
    ("Known program money ($M, rounded)", round(total), 756),
    ("Arts share of money (%)", round(by_area_money["Arts"] / total * 100), 74),
    ("Arts partners", len(by_area_partners["Arts"]), 53),
    ("Medical Research partners", len(by_area_partners["Medical Research"]), 10),
    ("Medical Research money ($M)", by_area_money["Medical Research"], 12.1),
    ("Humanity AI share of Arts money (%)", round(500 / by_area_money["Arts"] * 100), 90),
    ("Humanity AI share of all money (%)", round(500 / total * 100), 66),
    ("Mosaic size vs Humanity AI (%), below 1", round(mosaic["amount"] / hai["amount"] * 100, 1) < 1, True),
    ("Mosaic partners", len(mosaic["partners"]), 25),
    ("Humanity AI partners", len(hai["partners"]), 9),
    ("Humanity AI partner endowments ($B)", round(hai_endow, 1), 43.6),
    ("...as a multiple of DDF's endowment (rounded)", round(hai_endow / E["DDF"]), 20),
    ("Ford programs", counts["Ford"], 5),
    ("Mellon programs", counts["Mellon"], 5),
    ("Ford and Mellon programs all in Arts", all(p["area"] == "Arts" for f in ("Ford", "Mellon") for p in joins[f]), True),
    ("Highest count after Ford/Mellon", sorted(counts.values())[-3], 3),
    ("Partners in 2 programs", sum(1 for c in counts.values() if c == 2), 8),
    ("Partners who joined only once", sum(1 for c in counts.values() if c == 1), 69),
    ("Partners crossing areas", crossers, ["Hewlett", "Packard"]),
    ("2008: programs, partners", by_year(2008), (1, 1)),
    ("2020: programs, partners", by_year(2020), (4, 46)),
    ("New partners in 2020", sum(1 for f in partners if first_year(f) == 2020), 44),
    ("2024: programs, partners", by_year(2024), (9, 74)),
    ("2026: programs, partners", by_year(2026), (13, 80)),
    ("Programs started 2020 or later", sum(1 for p in P if p["year"] >= 2020), 11),
    ("Partners with an endowment figure", sum(1 for f in partners if f in E), 23),
    ("Programs with no amount", sum(1 for p in P if p["amount"] is None), 2),
]

# The page must embed the same data as the JSON file.
html = (root / "index.html").read_text()
m = re.search(r'<script type="application/json" id="ddf-data">(.*?)</script>', html, re.S)
embedded = json.loads(m.group(1).replace("<\\/", "</")) if m else None
checks.append(("index.html embeds the same data", embedded == D, True))

fails = 0
for name, got, want in checks:
    ok = got == want
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {got}" + ("" if ok else f" (expected {want})"))
print(f"\n{len(checks) - fails} of {len(checks)} checks passed.")
sys.exit(1 if fails else 0)
