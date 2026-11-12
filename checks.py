"""Consistency checks on Table 4 and the summaries the paper reports, needing no generator except
where a check compares the printed table with the unrounded values replay.py generates.

Paper (Results and Table 5): means 24.05% and 37.68%, difference +13.63%, paired t-test
p < 0.00000113, Wilcoxon p = 0.00006.
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table4.csv", encoding="utf-8")))
het = np.array([float(r["NB (%) in heterologous bone graft"]) for r in rows])
aut = np.array([float(r["NB (%) in autologous dentin graft"]) for r in rows])
dif = np.array([float(r["Difference between the two groups (%)"]) for r in rows])

np.random.seed(42)                       # the recipe of replay.py, unrounded
g_het = np.random.normal(24, 5, 15)
g_aut = np.random.normal(40, 6, 15)

print("1. The Difference column is computed from unrounded values.")
from_printed = np.round(aut - het, 1)
off = [i + 1 for i in range(15) if abs(from_printed[i] - dif[i]) > 1e-9]
print(f"   printed autologous - printed heterologous, to 1 decimal, equals the printed Difference in "
      f"{15 - len(off)} of 15 rows; it differs by 0.1 in subjects {off}")
for i in [o - 1 for o in off]:
    print(f"     subject {i + 1}: {aut[i]} - {het[i]} = {from_printed[i]:.1f}, printed {dif[i]}, "
          f"unrounded generated difference {g_aut[i] - g_het[i]:.4f}")
same = sum(f"{g_aut[i] - g_het[i]:.1f}" == rows[i]["Difference between the two groups (%)"] for i in range(15))
print(f"   unrounded generated difference, to 1 decimal, equals the printed Difference in {same} of 15 rows")

print("\n2. Means (paper: 24.05% heterologous, 37.68% autologous, difference +13.63%).")
print(f"   printed columns:       heterologous {het.mean():.4f}, autologous {aut.mean():.4f}, "
      f"difference of means {aut.mean() - het.mean():.4f}, mean of printed Difference {dif.mean():.4f}")
print(f"   unrounded generated:   heterologous {g_het.mean():.4f}, autologous {g_aut.mean():.4f}, "
      f"mean difference {(g_aut - g_het).mean():.4f}")
print(f"   sample SDs (printed):  heterologous {het.std(ddof=1):.2f}, autologous {aut.std(ddof=1):.2f} "
      f"(generator parameters 5 and 6; the paper reports no SD)")

print("\n3. Paired t-test (paper: p < 0.00000113).")
for label, a, b in (("printed columns", aut, het), ("unrounded generated", g_aut, g_het)):
    t = stats.ttest_rel(a, b)
    print(f"   {label:22s} t(14) = {t.statistic:.3f}, p = {t.pvalue:.4e}")
t = stats.ttest_1samp(dif, 0)
print(f"   {'printed Difference':22s} t(14) = {t.statistic:.3f}, p = {t.pvalue:.4e}")

print("\n4. Wilcoxon signed-rank test (paper: p = 0.00006).")
print(f"   positive differences: {(dif > 0).sum()} of 15")
w_exact = stats.wilcoxon(aut, het, method="exact")
w_approx = stats.wilcoxon(aut, het, method="approx", correction=False)
print(f"   exact two-sided p = {w_exact.pvalue:.6f} (= 2 / 2**15 = {2 / 2 ** 15:.6f}); "
      f"normal approximation p = {w_approx.pvalue:.5f}")

print("\n5. Ties in the heterologous column.")
vals, counts = np.unique(het, return_counts=True)
print("   printed values occurring more than once: "
      + ", ".join(f"{v} x{c}" for v, c in zip(vals, counts) if c > 1))
print(f"   subjects 5 and 6 unrounded: {g_het[4]:.5f} and {g_het[5]:.5f}")
