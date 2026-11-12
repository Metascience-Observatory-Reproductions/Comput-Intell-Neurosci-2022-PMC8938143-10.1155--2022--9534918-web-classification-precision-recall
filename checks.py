"""Consistency checks on PMC8938143 that need no random-number generator: Table 2 against the
paper's own figures and text, and Table 1's totals.

`figure_bars.csv` holds the bar lengths of Figures 5 and 6, read from the vector graphics of the
article PDF by `extract_figures.py` (to about +/-0.004, the drawing's own precision).

Run:  python checks.py      (needs only numpy)
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
COLS = ["TFIDF", "PageRank", "WordRank"]

t2 = list(csv.DictReader(open(HERE / "table2_precision_recall.csv", encoding="utf-8")))
T = np.array([[float(r[c]) for c in COLS] for r in t2])          # 18 x 3, rows in printed order
cats = [r["Category"] for r in t2[::2]]
P, Rc = T[0::2], T[1::2]                                          # 9 x 3 each
bars = list(csv.DictReader(open(HERE / "figure_bars.csv", encoding="utf-8")))

# 1. Table 2 values
v = T.ravel()
print("1. Table 2: 54 values from {:.4f} to {:.4f}, mean {:.4f}; {} below 0.10 and {} above 0.90; "
      "every cell printed with exactly 4 decimals ({} with a trailing zero: {})."
      .format(v.min(), v.max(), v.mean(), (v < 0.10).sum(), (v > 0.90).sum(),
              sum(r[c].endswith("0") for r in t2 for c in COLS),
              ", ".join(r[c] for r in t2 for c in COLS if r[c].endswith("0"))))
for j, c in enumerate(COLS):
    print(f"   {c}: P {P[:, j].min():.4f}-{P[:, j].max():.4f}, R {Rc[:, j].min():.4f}-{Rc[:, j].max():.4f}")

# 2. Figure 5 ("FI value performance evaluation"): bars vs Table 2
f5 = {s: np.array([float(b["bar_value"]) for b in bars if b["figure"] == "Figure 5" and b["series"] == s])
      for s in ["F1-TFIDF", "F1-PR", "F1-WR"]}
F5 = np.column_stack(list(f5.values()))                            # 9 categories x 3
f1 = 2 * P * Rc / (P + Rc)                                         # F1 from Table 2's P and R
d_first9 = np.abs(F5 - T[:9]).max()
d_f1 = np.abs(F5 - f1)
print(f"2. Figure 5 (27 bars, 'Species' 1-9, legend F1-TFIDF, F1-PR, F1-WR):")
print(f"   bars vs the first 9 rows of the Table 2 columns (Game P ... Medical health P): "
      f"max |difference| {d_first9:.4f}")
print(f"   bars vs F1 = 2PR/(P+R) of categories 1-9 from Table 2: max |difference| {d_f1.max():.4f}; "
      f"{(d_f1 < 0.01).sum()} of 27 bars within 0.01")
for k in range(9):
    print(f"   Species {k + 1}: bars " + " ".join(f"{x:.3f}" for x in F5[k])
          + f" | Table 2 row {k + 1} ({t2[k]['Category']} {t2[k]['Evaluation index']}) "
          + " ".join(f"{x:.4f}" for x in T[k])
          + f" | F1 of {cats[k]} " + " ".join(f"{x:.3f}" for x in f1[k]))

# 3. Figure 6 ("Impact of preclassification methods"): bars vs Table 2 rows 7-9
print("3. Figure 6 (6 bars) vs Table 2 rows 7-9 (Transportation and Tourism P, R; Medical health P):")
f6 = {}
for b in bars:
    if b["figure"] == "Figure 6":
        f6[(b["series"].split()[0], b["position"])] = float(b["bar_value"])
for s, j in (("Original", 0), ("Add", 1)):
    name = "Original web page classification algorithm" if s == "Original" else \
        "Add pre-classified classification algorithm"
    got = np.array([f6[(s, k)] for k in ("Precision", "Recall", "F1")])
    want = T[6:9, j]
    print(f"   {name}: Precision, Recall, F1 bars " + ", ".join(f"{x:.4f}" for x in got)
          + f" | {COLS[j]} rows 7-9 " + ", ".join(f"{x:.4f}" for x in want)
          + f" | max |difference| {np.abs(got - want).max():.4f}")
    p, r, f = got
    print(f"     F1 bar {f:.3f}; 2PR/(P+R) of its own P and R bars = {2 * p * r / (p + r):.3f}; "
          f"F1 bar larger than both P and R bars: {f > max(p, r)}")

# 4. the text's figures for Figure 5
labels = [f"{r['Category']} {r['Evaluation index']}" for r in t2]
print("4. Text (section 4.1) on Figure 5: TF-IDF 'can basically reach 0.741, and the minimum value can "
      "reach 0.632'; 'the difference between the two is 0.286'.")
for s, a in f5.items():
    print(f"   {s} bars: min {a.min():.3f}, max {a.max():.3f}, mean {a.mean():.3f}")
print(f"   0.741 - 0.632 = {0.741 - 0.632:.3f}; Table 2 cells that round to 0.632 or 0.741: "
      + ", ".join(f"{COLS[j]} '{labels[i]}' {T[i, j]:.4f}" for i in range(18) for j in range(3)
                  if round(T[i, j], 3) in (0.632, 0.741)))

# 5. Table 1 totals
t1 = list(csv.DictReader(open(HERE / "table1_dataset.csv", encoding="utf-8")))
tr = [int(r["Number of training samples"]) for r in t1 if r["Serial number"] != "Total"]
te = [int(r["Number of test samples"]) for r in t1 if r["Serial number"] != "Total"]
tot = [r for r in t1 if r["Serial number"] == "Total"][0]
print(f"5. Table 1: training samples sum {sum(tr)} (printed Total {tot['Number of training samples']}); "
      f"test samples sum {sum(te)} (printed Total {tot['Number of test samples']}).")

# 6. section 3.3 arithmetic
pairs, crops = 1200, 25
print(f"6. Section 3.3 (NYU-Depth V2 image pairs): {pairs} pairs x {crops} crops = {pairs * crops:,}; "
      f"with the 90, 180 and 270 degree rotations = {pairs * crops * 4:,}; mirrored = {pairs * crops * 8:,}. "
      "The text gives 70,000, then 80,000, then 140,000.")
