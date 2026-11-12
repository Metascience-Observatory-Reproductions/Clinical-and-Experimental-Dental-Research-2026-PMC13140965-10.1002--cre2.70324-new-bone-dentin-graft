"""Regenerate Table 4 of Ferragina et al. (2026), Clin Exp Dent Res 12(2): e70324, with NumPy.

One program, seeded once, drawing in order:

    np.random.seed(42)
    heterologous = np.random.normal(24, 5, 15)    # stream positions 0-14
    autologous   = np.random.normal(40, 6, 15)    # stream positions 15-29
    difference   = autologous - heterologous     # from the unrounded values

Each column is then printed to one decimal. The script compares every cell of `table4.csv` (the
table as published) with the generated value rounded to one decimal, writes `compare.csv`, and
exits non-zero on any mismatch.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
HET = "NB (%) in heterologous bone graft"
AUT = "NB (%) in autologous dentin graft"
DIF = "Difference between the two groups (%)"

np.random.seed(42)
het = np.random.normal(24, 5, 15)
aut = np.random.normal(40, 6, 15)
gen = {HET: het, AUT: aut, DIF: aut - het}

rows = list(csv.DictReader(open(HERE / "table4.csv", encoding="utf-8")))
assert len(rows) == 15

out, ok = [], {c: 0 for c in gen}
for i, r in enumerate(rows):
    rec = {"Subject": r["Subject"]}
    for col, g in gen.items():
        printed = r[col]
        value = float(g[i])
        if f"{value:.1f}" == printed:      # the printed cell is the generated value to 1 decimal
            ok[col] += 1
        d = float(printed) - value
        rec[f"{col}_published"] = printed
        rec[f"{col}_generated"] = repr(value)
        rec[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for col in gen:
    print(f"{col}: {ok[col]} of {len(rows)} cells reproduced")
n_ok, n = sum(ok.values()), len(rows) * len(gen)
print(f"\n{n_ok} of {n} Table 4 cells reproduced at the printed precision.")
sys.exit(0 if n_ok == n else 1)
