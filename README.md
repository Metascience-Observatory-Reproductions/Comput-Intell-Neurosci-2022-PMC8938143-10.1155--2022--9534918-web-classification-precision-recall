# Reproducing data in "Web Page Classification Algorithm Based on Deep Learning" with a random number generator

## Summary

- All **54 value cells of Table 2** (precision P and recall R of three algorithms, TFIDF,
  PageRank and WordRank, for nine web page categories) equal, to all 4 printed decimals, the first
  54 numbers of MATLAB's default random stream: `rng('default'); rand(18, 3)`.
- The paper presents Table 2 as test results: "Table 2 shows the P and R values of the three
  algorithms" (section 4.1). It does not say that any values were simulated or random.
- The bars of **Figure 5**, labelled F1 values, are the first 9 rows of the same three columns
  (within 0.0033, read from the PDF's vector graphics), not F1 values computed from Table 2's P and
  R. The 6 bars of **Figure 6** are rows 7–9 of the TFIDF and PageRank columns.
- In Figure 6, the "Original" algorithm's F1 bar (0.955) is larger than both its precision (0.279)
  and recall (0.547) bars. F1, the harmonic mean of P and R, cannot be larger than both.

## Paper

Yu Y. "Web Page Classification Algorithm Based on Deep Learning." *Computational Intelligence and
Neuroscience* 2022; 2022: Article ID 9534918, published 14 March 2022 (received 23 December
2021, accepted 22 February 2022). Single author, School of Computer Engineering, JiMei University,
Xiamen. [doi:10.1155/2022/9534918](https://doi.org/10.1155/2022/9534918) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC8938143).

## Table

Table 2 is captioned "Estimation of P and R values of WPC effects under three algorithms." It has
18 rows: nine page categories (the nine genres of Table 1, "Chinese web page classification data
set"), each with a P row and an R row. Its value columns are TFIDF, PageRank and WordRank, all
printed with 4 decimals. It has no footnote. `table2_precision_recall.csv` is the table
transcribed from the article XML; it was checked against the PDF.

What the paper says about it (section 4.1, "Analysis of WPC Effectiveness Based on Semantic
Graph"):

> Three indicators are used to test performance, namely: accuracy (P), recall speed (R), and F1.
> The test results are as follows. Table 2 shows the P and R values of the three algorithms.
> Figure 5 shows the performance test results of the F1 values of the three algorithms.

The text then draws conclusions from them: "Compared with the TF-IDF and PageRank algorithms, the
WordRank algorithm not only considers the statistics of word frequencies between web page
categories but also considers the continuous morpheme coherence between texts", "thus showing
excellent classification ability", and, from Figure 5, "the WordRank algorithm has another
advantage: relatively stable."

On the setup, section 3.1 ("Experimental Environment") names "TensorFlow-gpu" and "the IDE is
Pycharm"; MATLAB is not mentioned. Section 3.3 ("Training Data Set") describes "1200 pairs of
depth-intensity map image pairs collected from the NYU-Depth V2 data set", not web pages. Data
availability: "The data that support the findings of this study are available from the
corresponding author upon reasonable request."

## Finding

```matlab
rng('default')      % MATLAB's startup state: Mersenne Twister, seed 5489
x = rand(18, 3)     % displayed with 4 decimals: Table 2, columns TFIDF, PageRank, WordRank
```

- **All 54 cells.** Each column is 18 uniform draws on [0, 1), printed rounded to 4 decimals.
  Rows are in the table's printed order (Game P, Game R, Video P, ... Educational culture R).
- **One matrix.** TFIDF is stream positions 0–17 (0-based), PageRank 18–35 and WordRank 36–53:
  the first 54 draws. This is the column-by-column order in which MATLAB fills `rand(18, 3)`, so a single call
  in a fresh MATLAB session gives the whole table. MATLAB's default display (`format short`) shows
  4 decimals, including trailing zeros such as 0.1270, as in the table.
- **No derived columns.** Table 2 has no totals or averages, and the other two tables are not
  matched (see *Not explained*).
- The paper does not say that any values in Table 2, or Figures 5 and 6, were simulated, random or
  illustrative.

Run `python replay.py` (NumPy only) or `octave --no-gui --quiet replay.m` (MATLAB or GNU Octave).
Each regenerates the table and compares every printed cell; `replay.py` writes `compare.csv` and
exits non-zero on any mismatch. Their last lines are:

    54 of 54 Table 2 cells reproduced at their printed precision (4 decimals).
    54 of 54 Table 2 cells reproduced at their printed precision in MATLAB/Octave.

## Published vs generated values

Generated values are rounded to 4 decimals as printed; `compare.csv` has the generator's exact
output and the difference. All 54 pairs are identical.

<table>
<tr><th rowspan="2">Category</th><th rowspan="2">Evaluation index</th><th colspan="2">TFIDF</th><th colspan="2">PageRank</th><th colspan="2">WordRank</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>Game</td><td>P</td><td>0.8147</td><td>0.8147</td><td>0.7922</td><td>0.7922</td><td>0.6948</td><td>0.6948</td></tr>
<tr><td>Game</td><td>R</td><td>0.9058</td><td>0.9058</td><td>0.9595</td><td>0.9595</td><td>0.3171</td><td>0.3171</td></tr>
<tr><td>Video</td><td>P</td><td>0.1270</td><td>0.1270</td><td>0.6557</td><td>0.6557</td><td>0.9502</td><td>0.9502</td></tr>
<tr><td>Video</td><td>R</td><td>0.9134</td><td>0.9134</td><td>0.0357</td><td>0.0357</td><td>0.0344</td><td>0.0344</td></tr>
<tr><td>Newspapers</td><td>P</td><td>0.6324</td><td>0.6324</td><td>0.8491</td><td>0.8491</td><td>0.4387</td><td>0.4387</td></tr>
<tr><td>Newspapers</td><td>R</td><td>0.0975</td><td>0.0975</td><td>0.9340</td><td>0.9340</td><td>0.3816</td><td>0.3816</td></tr>
<tr><td>Transportation and Tourism</td><td>P</td><td>0.2785</td><td>0.2785</td><td>0.6787</td><td>0.6787</td><td>0.7655</td><td>0.7655</td></tr>
<tr><td>Transportation and Tourism</td><td>R</td><td>0.5469</td><td>0.5469</td><td>0.7577</td><td>0.7577</td><td>0.7952</td><td>0.7952</td></tr>
<tr><td>Medical health</td><td>P</td><td>0.9575</td><td>0.9575</td><td>0.7431</td><td>0.7431</td><td>0.1869</td><td>0.1869</td></tr>
<tr><td>Medical health</td><td>R</td><td>0.9649</td><td>0.9649</td><td>0.3922</td><td>0.3922</td><td>0.4898</td><td>0.4898</td></tr>
<tr><td>Job search</td><td>P</td><td>0.1576</td><td>0.1576</td><td>0.6555</td><td>0.6555</td><td>0.4456</td><td>0.4456</td></tr>
<tr><td>Job search</td><td>R</td><td>0.9706</td><td>0.9706</td><td>0.1712</td><td>0.1712</td><td>0.6463</td><td>0.6463</td></tr>
<tr><td>Finance and Finance</td><td>P</td><td>0.9572</td><td>0.9572</td><td>0.7060</td><td>0.7060</td><td>0.7094</td><td>0.7094</td></tr>
<tr><td>Finance and Finance</td><td>R</td><td>0.4854</td><td>0.4854</td><td>0.0318</td><td>0.0318</td><td>0.7547</td><td>0.7547</td></tr>
<tr><td>Physical education</td><td>P</td><td>0.8003</td><td>0.8003</td><td>0.2769</td><td>0.2769</td><td>0.2760</td><td>0.2760</td></tr>
<tr><td>Physical education</td><td>R</td><td>0.1419</td><td>0.1419</td><td>0.0462</td><td>0.0462</td><td>0.6797</td><td>0.6797</td></tr>
<tr><td>Educational culture</td><td>P</td><td>0.4218</td><td>0.4218</td><td>0.0971</td><td>0.0971</td><td>0.6551</td><td>0.6551</td></tr>
<tr><td>Educational culture</td><td>R</td><td>0.9157</td><td>0.9157</td><td>0.8235</td><td>0.8235</td><td>0.1626</td><td>0.1626</td></tr>
</table>

## Figures 5 and 6

Figures 5 and 6 are vector graphics in the publisher's PDF, so their bar lengths can be read from
the drawing coordinates. `extract_figures.py` reads them against each figure's own axis tick marks
and writes `figure_bars.csv`.

- **Figure 5** ("FI value performance evaluation of WPC effect under three algorithms") has 27 bars:
  "Species" 1–9, with the legend F1-TFIDF, F1-PR and F1-WR. The bars for Species *k* are row *k*
  of Table 2's three columns, for rows 1–9 (Game P to Medical health P), within 0.0033. They are
  not F1 = 2PR/(P+R) of the nine categories: those differ from the bars by up to 0.89, and none of
  the 27 is within 0.01. In MATLAB terms the figure is `bar(x(1:9, :))`.
- **Figure 6** ("Impact of preclassification methods on classification algorithms") has Precision,
  Recall and F1 bars for "Original web page classification algorithm" and "Add pre-classified
  classification algorithm". They are rows 7–9 of the TFIDF and PageRank columns (Transportation
  and Tourism P and R, then Medical health P), within 0.0023: `x(7:9, 1:2)`.

## Supporting observations (`python checks.py`)

1. **Range.** The 54 values run from 0.0318 to 0.9706 (mean 0.5570). Six are below 0.10 and ten
   above 0.90. For example, Video has P 0.6557 and R 0.0357 under PageRank, and Job search has
   P 0.1576 and R 0.9706 under TFIDF.
2. **Figure 5 is not F1.** See above: the "F1" bars equal Table 2 cells, max difference 0.0033,
   against up to 0.89 for F1 computed from Table 2.
3. **Figure 6's F1 is impossible for one algorithm.** The "Original" bars are P 0.279, R 0.547 and
   F1 0.955. F1 from those P and R is 0.369. For "Add pre-classified", F1 from its own bars is
   0.714 against a bar of 0.741.
4. **The text's numbers for Figure 5.** Section 4.1 says the TF-IDF algorithm "can basically reach
   0.741, and the minimum value can reach 0.632", and "the difference between the two is 0.286".
   The F1-TFIDF bars run from 0.099 to 0.960; 0.741 − 0.632 is 0.109. Only 0.632 matches a Table 2
   cell (TFIDF, Newspapers P, 0.6324).
5. **Table 1 adds up.** Training samples sum to 3911 and test samples to 1867, the printed totals.
6. **Section 3.3 arithmetic.** 1200 image pairs × 25 crops is 30,000; with three rotations it is
   120,000, and mirrored 240,000. The text gives 70,000, then 80,000, then 140,000.

## Not explained

- **Table 1** (training and test sample counts per genre) is not reproduced: the deep `rngdetect`
  screen of both columns found nothing (`screen/table1_counts.csv`, output in `screen/out/`). With
  9 integers per column the screen has little power, so this does not show they are measured.
- **Figure 7** ("Comparison test results") is drawn as smoothed curves over five categories, and
  the abstract's figures (354 s against 2436 s; 6.35 against 186.25 for memory) were not traced to
  any generator. Figure 4 (a pie chart of the data set) was not compared with Table 1.
- **Why the program is MATLAB.** The stream and the column-by-column fill match MATLAB's
  `rand(18, 3)`. NumPy seeded with 5489 and reshaped in column order gives the same numbers, but
  5489 is MATLAB's default seed, not a common NumPy choice. The paper names only Python tools.

## Open checks

- No earlier version (thesis, preprint or conference paper) was found in one web search; the search
  found no retraction notice or correction either, which is not a full check.
- The data, which the Data Availability statement offers "upon reasonable request", have not been
  requested.
- Whether the three algorithms were run at all cannot be checked from the article.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 2, column 'TFIDF' | `np.random.seed(5489)`, then `0 + 1 * np.random.random_sample(18)` | `rng('default')`, then `0 + 1 * rand(18, 1)` | 0–17 | 18 of 18 |
| F1B2 | Table 2, column 'PageRank' | `np.random.seed(5489)`, then `0 + 1 * np.random.random_sample(36)` | `rng('default')`, then `0 + 1 * rand(36, 1)` | 18–35 | 18 of 18 |
| F1B3 | Table 2, column 'WordRank' | `np.random.seed(5489)`, then `0 + 1 * np.random.random_sample(54)` | `rng('default')`, then `0 + 1 * rand(54, 1)` | 36–53 | 18 of 18 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the table, the generating recipe, checks, what is not explained, status |
| `table2_precision_recall.csv` | Table 2 as printed, 18 rows, the paper's column names |
| `table1_dataset.csv` | Table 1 as printed, for `checks.py` and the screen |
| `replay.py` | regenerates Table 2 with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave (Octave loads MATLAB's default state from the file) |
| `checks.py` | consistency checks: Table 2 against Figures 5 and 6 and the text, Table 1 totals |
| `extract_figures.py` | reads the bars of Figures 5 and 6 from the article PDF (needs PyMuPDF and `sources/`) |
| `figure_bars.csv` | the 33 bar lengths written by `extract_figures.py` |
| `compare.csv` | per row: published value, generated value (the generator's exact output) and diff (published − generated) for each column |
| `screen/` | Table 1's columns as screened with `rngdetect screen --gpu --deep`, and its output |
| `requirements.txt` | `numpy` |
| `sources/` | the article PDF, for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgments). "The authors thank the Department of Higher Education of the Ministry of Education of the People's Republic of China for its financial support for the cooperative education project of industry-university cooperation under the contract 201702038005."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
