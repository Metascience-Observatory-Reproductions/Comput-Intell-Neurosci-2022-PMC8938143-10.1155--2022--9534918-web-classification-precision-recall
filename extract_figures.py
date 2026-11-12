"""Read the bar heights of Figures 5 and 6 from the vector graphics of the article PDF.

Figures 5 and 6 are drawn as vector rectangles in the publisher's PDF (page 8), so each bar's
length can be read exactly from its coordinates, against the figure's own axis tick marks.
This script writes `figure_bars.csv`, which is committed; `checks.py` compares it with Table 2.

Needs PyMuPDF (`pip install pymupdf`) and the article PDF, which is not committed:
    sources/10.1155--2022--9534918.pdf
    (https://pmc-oa-opendata.s3.amazonaws.com/PMC8938143.1/PMC8938143.1.pdf, CC BY)

Run:  python extract_figures.py
"""

import csv
from collections import defaultdict
from pathlib import Path

import fitz  # PyMuPDF

HERE = Path(__file__).resolve().parent
PDF = HERE / "sources" / "10.1155--2022--9534918.pdf"

page = fitz.open(PDF)[7]           # printed page 8
drawings = page.get_drawings()


def key(c):
    return tuple(round(v, 3) for v in c)


rows = []

# --- Figure 5: vertical bars, y axis 0-1 (plot box x 211.9-412.4, y 78.4-212.5) ---------------
FIG5 = fitz.Rect(205, 70, 420, 215)
yticks = sorted({round(it[1].y, 2) for g in drawings for it in g["items"]
                 if it[0] == "l" and FIG5.contains(g["rect"]) and abs(it[1].y - it[2].y) < 0.01
                 and 211 < it[1].x < 215})
y_zero, y_one = max(yticks), min(yticks)     # tick marks for 0 and 1
series = defaultdict(list)
for g in drawings:
    r = g["rect"]
    if g.get("fill") and FIG5.contains(r) and r.width < 10 and r.height > 0.5:
        series[key(g["fill"])].append(r)
# legend order (F1-TFIDF, F1-PR, F1-WR) is the left-to-right order of the bars in each group
order = sorted(series, key=lambda c: min(r.x0 for r in series[c]))
names = ["F1-TFIDF", "F1-PR", "F1-WR"]
for name, c in zip(names, order):
    for i, r in enumerate(sorted(series[c], key=lambda r: r.x0), start=1):
        v = (y_zero - r.y0) / (y_zero - y_one)
        rows.append({"figure": "Figure 5", "series": name, "position": i,
                     "bar_value": f"{v:.4f}"})

# --- Figure 6: horizontal bars, x axis 0-1 ----------------------------------------------------
FIG6 = fitz.Rect(340, 300, 545, 430)
xticks = sorted({round(it[1].x, 2) for g in drawings for it in g["items"]
                 if it[0] == "l" and FIG6.contains(g["rect"]) and abs(it[1].x - it[2].x) < 0.01
                 and 423 < max(it[1].y, it[2].y) < 425})
x_zero, x_one = min(xticks), max(xticks)
series = defaultdict(list)
for g in drawings:
    r = g["rect"]
    if g.get("fill") and FIG6.contains(r) and r.height > 5:
        series[key(g["fill"])].append(r)
# light blue = "Original web page classification algorithm", yellow = "Add pre-classified ..."
legend = {key((0.5683680772781372, 0.8401464819908142, 0.8973067998886108)):
          "Original web page classification algorithm",
          key((1.0, 0.8346074819564819, 0.03620965778827667)):
          "Add pre-classified classification algorithm"}
labels = {0: "Precision", 1: "Recall", 2: "F1"}     # bottom to top
for c, rs in series.items():
    for i, r in enumerate(sorted(rs, key=lambda r: -r.y0)):
        v = (r.x1 - x_zero) / (x_one - x_zero)
        rows.append({"figure": "Figure 6", "series": legend[c], "position": labels[i],
                     "bar_value": f"{v:.4f}"})

with open(HERE / "figure_bars.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, ["figure", "series", "position", "bar_value"])
    w.writeheader()
    w.writerows(rows)
print(f"axis ticks: Figure 5 y(0)={y_zero}, y(1)={y_one}; Figure 6 x(0)={x_zero}, x(1)={x_one}")
print(f"{len(rows)} bars written to figure_bars.csv")
