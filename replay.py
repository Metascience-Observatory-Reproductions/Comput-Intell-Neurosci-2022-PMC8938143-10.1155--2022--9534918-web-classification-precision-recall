"""Regenerate Table 2 of PMC8938143 from MATLAB's default random stream, using NumPy only.

Paper: Yu Y. "Web Page Classification Algorithm Based on Deep Learning", Computational
Intelligence and Neuroscience 2022, Article ID 9534918. https://doi.org/10.1155/2022/9534918

Table 2 ("Estimation of P and R values of WPC effects under three algorithms") has 18 rows
(9 page categories x P and R) and three value columns, TFIDF, PageRank and WordRank, printed
with 4 decimals. `table2_precision_recall.csv` is the table transcribed from the article XML
(checked against the PDF). The recipe, in MATLAB:

    rng('default')        % MATLAB's startup state: Mersenne Twister, seed 5489
    x = rand(18, 3)       % displayed with 4 decimals (format short) = Table 2

MATLAB fills the 18 x 3 matrix column by column, so TFIDF is draws 0-17, PageRank 18-35 and
WordRank 36-53. NumPy's RandomState(5489).random_sample gives the same doubles.

Writes compare.csv (published, generated = the exact generator output before rounding,
diff = published - generated) and exits non-zero unless every cell's printed text equals the
generated value rounded to 4 decimals.

Run:  python replay.py      (needs only numpy)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
COLS = ["TFIDF", "PageRank", "WordRank"]

# --- the generating recipe: rng('default'); x = rand(18, 3) --------------------------------
draws = np.random.RandomState(5489).random_sample(54)
x = draws.reshape(3, 18).T          # column-major fill, as MATLAB's rand(18, 3)

# --- compare with the published table ------------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table2_precision_recall.csv", encoding="utf-8")))
assert len(rows) == 18

out, tally = [], {c: 0 for c in COLS}
for i, r in enumerate(rows):
    rec = {"table_row": i + 1, "Category": r["Category"], "Evaluation index": r["Evaluation index"],
           "stream_positions": f"{i}, {18 + i}, {36 + i}"}
    for j, col in enumerate(COLS):
        printed = r[col]
        g = float(x[i, j])
        ok = printed == f"{g:.4f}"
        tally[col] += ok
        d = float(printed) - g
        rec[f"{col}_published"] = printed
        rec[f"{col}_generated"] = repr(g)
        rec[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
        if not ok:
            print(f"  MISMATCH row {i + 1} {col}: published {printed}, generated {g:.4f}")
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for j, col in enumerate(COLS):
    print(f"{col}: {tally[col]} of 18 cells reproduced (stream positions {18 * j}-{18 * j + 17})")
ok = sum(tally.values())
print(f"\n{ok} of 54 Table 2 cells reproduced at their printed precision (4 decimals).")
sys.exit(0 if ok == 54 else 1)
