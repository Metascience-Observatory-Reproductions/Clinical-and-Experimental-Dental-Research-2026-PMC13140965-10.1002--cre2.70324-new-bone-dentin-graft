# Reproducing data in "Split‐Mouth Comparison Between Autologous Dentin and Heterologous Bone in Bone Regeneration: Clinical Study on 15 Patients" with a random number generator

## Summary

- All **45 cells of Table 4** are reproduced: the per-patient percentage of new bone (NB) for
  15 patients under each graft, and the per-patient difference.
- The recipe is NumPy's legacy generator with seed 42: `normal(24, 5, 15)` for the heterologous
  graft, then `normal(40, 6, 15)` for the autologous dentin graft, then the difference of the
  two unrounded columns, each printed to one decimal.
- The paper presents the table as histomorphometric measurements: "The data represent the
  percentage of NB found 4 months after grafting for both techniques (heterologous vs.
  autologous)." No simulation is mentioned anywhere in the article.
- The printed Difference column follows the unrounded generated values, not the printed
  columns: in 4 of 15 rows it differs by 0.1 from the difference of the printed numbers, and in
  all 15 it equals the unrounded generated difference.
- The paper's means (24.05% and 37.68%) and paired t-test p-value (0.00000113) agree with these
  15 pairs.

## Paper

Ferragina F., Sottile A. R., Luccisano S., Cristofaro M. G. "Split‐Mouth Comparison Between
Autologous Dentin and Heterologous Bone in Bone Regeneration: Clinical Study on 15 Patients."
*Clinical and Experimental Dental Research* 2026; 12(2): e70324.
[doi:10.1002/cre2.70324](https://doi.org/10.1002/cre2.70324) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13140965).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

**Table 4** lists, for subjects 1–15, "NB (%) in heterologous bone graft", "NB (%) in autologous
dentin graft" and "Difference between the two groups (%)". `table4.csv` is the table as
published, transcribed from the Europe PMC XML.

What the paper says about these values:

- Table 4 caption: "The data represent the percentage of NB found 4 months after grafting for
  both techniques (heterologous vs. autologous)."
- Results: "A quantitative analysis of the data was conducted to assess the percentage of NB 4
  months after grafting for both techniques (heterologous vs. autologous), as detailed in
  Table 4."
- Methods (Histomorphometry): the areas "were expressed as a percentage of the total area of the
  analyzed field (%NB, %RB, and %MC)", and "Histomorphometric analysis was performed using
  ImageJ software (version 1.53k; National Institutes of Health, Bethesda, MD, USA) by a blinded
  examiner."
- Methods (Statistical Analysis): "The analysis was performed using SPSS 30.0.0 statistical
  software for Windows".
- Table 5 is titled "Comprehensive overview of the primary data collected." and reports the
  means 24.05% and 37.68%, the difference +13.63% and p < 0.001 for both tests.
- Data Availability Statement: "The data are available upon request from the corresponding
  author, for privacy reasons."

The only computer-generated randomness the paper describes is the allocation of sides: "Randomization of the treatment sites (left vs. right side) was performed using a computer‐generated sequence" (Materials and Methods).

## Finding

The whole table is reproduced by one short program:

```python
import numpy as np
np.random.seed(42)
heterologous = np.random.normal(24, 5, 15)      # NB (%) in heterologous bone graft
autologous   = np.random.normal(40, 6, 15)      # NB (%) in autologous dentin graft
difference   = autologous - heterologous        # Difference between the two groups (%)
# each column printed to one decimal
```

- **Heterologous column: 15 of 15 cells.** Normal draws with mean 24 and SD 5, stream positions
  0–14.
- **Autologous column: 15 of 15 cells.** Normal draws with mean 40 and SD 6, stream positions
  15–29, directly after the heterologous column.
- **Difference column: 15 of 15 cells.** It is the difference of the **unrounded** generated
  values. Taking the difference of the printed values instead gives a number 0.1 away in
  subjects 3, 4, 13 and 15 (for subject 4, 34.6 − 31.6 = 3.0, printed 2.9; the unrounded
  difference is 2.9367).
- The rows are in stream order: subject *k* is draw *k* − 1 of each column.
- The article does not say that any of these values were simulated.

Run `python replay.py` (NumPy only). It regenerates every cell, writes `compare.csv`, exits
non-zero on any mismatch, and ends with:

    45 of 45 Table 4 cells reproduced at the printed precision.

## Published vs generated values

Generated values are rounded to one decimal, as printed. `compare.csv` has the exact generated
values and the differences.

<table>
<tr><th rowspan="2">Subject</th><th colspan="2">NB (%) in heterologous bone graft</th><th colspan="2">NB (%) in autologous dentin graft</th><th colspan="2">Difference between the two groups (%)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>26.5</td><td>26.5</td><td>36.6</td><td>36.6</td><td>10.1</td><td>10.1</td></tr>
<tr><td>2</td><td>23.3</td><td>23.3</td><td>33.9</td><td>33.9</td><td>10.6</td><td>10.6</td></tr>
<tr><td>3</td><td>27.2</td><td>27.2</td><td>41.9</td><td>41.9</td><td>14.6</td><td>14.6</td></tr>
<tr><td>4</td><td>31.6</td><td>31.6</td><td>34.6</td><td>34.6</td><td>2.9</td><td>2.9</td></tr>
<tr><td>5</td><td>22.8</td><td>22.8</td><td>31.5</td><td>31.5</td><td>8.7</td><td>8.7</td></tr>
<tr><td>6</td><td>22.8</td><td>22.8</td><td>48.8</td><td>48.8</td><td>26.0</td><td>26.0</td></tr>
<tr><td>7</td><td>31.9</td><td>31.9</td><td>38.6</td><td>38.6</td><td>6.7</td><td>6.7</td></tr>
<tr><td>8</td><td>27.8</td><td>27.8</td><td>40.4</td><td>40.4</td><td>12.6</td><td>12.6</td></tr>
<tr><td>9</td><td>21.7</td><td>21.7</td><td>31.5</td><td>31.5</td><td>9.8</td><td>9.8</td></tr>
<tr><td>10</td><td>26.7</td><td>26.7</td><td>36.7</td><td>36.7</td><td>10.0</td><td>10.0</td></tr>
<tr><td>11</td><td>21.7</td><td>21.7</td><td>40.7</td><td>40.7</td><td>19.0</td><td>19.0</td></tr>
<tr><td>12</td><td>21.7</td><td>21.7</td><td>33.1</td><td>33.1</td><td>11.4</td><td>11.4</td></tr>
<tr><td>13</td><td>25.2</td><td>25.2</td><td>42.3</td><td>42.3</td><td>17.0</td><td>17.0</td></tr>
<tr><td>14</td><td>14.4</td><td>14.4</td><td>36.4</td><td>36.4</td><td>22.0</td><td>22.0</td></tr>
<tr><td>15</td><td>15.4</td><td>15.4</td><td>38.2</td><td>38.2</td><td>22.9</td><td>22.9</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The Difference column was computed before rounding.** The printed Difference equals the
   unrounded generated difference, to one decimal, in 15 of 15 rows. The difference of the
   printed columns matches it in only 11 of 15 rows; subjects 3, 4, 13 and 15 are 0.1 off.
2. **The reported means agree with the table.**
   - Heterologous: 24.0467 from the printed column and 24.0517 unrounded; the paper reports
     24.05%.
   - Autologous: 37.6800 printed and 37.6801 unrounded; the paper reports 37.68%.
   - Difference: 13.6284 as the mean of the unrounded differences and 13.6333 as the difference
     of the printed means; the paper reports +13.63%. The mean of the printed Difference column
     is 13.6200.
   - The sample SDs of the printed columns are 4.97 and 4.67, near the generator's SDs of 5 and
     6. The paper reports no SD for these values.
3. **The paired t-test p-value agrees.** The Results give "a p ‐value less than 0.00000113
   (paired t ‐test)". A paired t-test on the printed columns gives t(14) = 8.133,
   p = 1.1290e-06; on the unrounded values, t(14) = 8.135, p = 1.1263e-06. A one-sample test on
   the printed Difference column gives p = 1.1774e-06, which does not round to the printed
   value.
4. **The Wilcoxon p-value is the exact one.** All 15 differences are positive. The exact
   two-sided signed-rank p-value is 2 / 2^15 = 0.000061, which matches the printed "0.00006".
   The normal approximation gives p = 0.00065.
5. **Ties.** The heterologous column prints 21.7 three times and 22.8 twice. Subjects 5 and 6
   are 22.82923 and 22.82932 before rounding: two consecutive draws of this stream that differ
   by less than 0.0001.

## Not explained

- **Other patient data.** The paper reports 15 patients, "nine of whom were female (60%) and six
  of whom were male (40%), with a mean age of 52 ± 8 years". No per-patient age or sex is
  published, so these could not be compared with the stream. The draws after position 29 do
  not appear in any table.
- **Tables 1–3** are text only (criteria and qualitative features) and contain no numbers to
  test.
- **The Wilcoxon p-value.** The printed value equals the exact test; whether the software named
  in the Methods reports the exact or the asymptotic p-value by default with these settings was
  not checked.

## Open checks

- No earlier version (preprint, thesis or conference abstract) of this study was found in a
  web search; a search of the authors' institutional repository was not made.
- The histological images in Figure 1 were not examined.

## Technical notes

- NumPy's legacy `normal(loc, scale, n)` is `loc + scale * standard_normal(n)` from the polar
  Box–Muller method, which produces normals in pairs. The first call takes 15 normals and leaves
  the second value of the eighth pair cached; the generator keeps it across calls, so the second
  call starts with it at stream position 15. Seeding once and drawing the two columns in order
  therefore reproduces both, and `replay.py` does exactly that. The screen labels this stream
  `numpy_legacy:normal:even`, seed 42.
- `screen/` holds an `rngdetect screen --gpu --deep` run on the Difference column alone. It
  finds no hit, as expected for a column that is a difference of two draws rather than a single
  block of draws.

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
published cell is reproduced.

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
| F1B1 | Table 4, column 'NB (%) in heterologous bone graft' | `np.random.seed(42)`, then `np.random.normal(24, 5, 15)` | — | 0–14 | 15 of 15 |
| F1B2 | Table 4, column 'NB (%) in autologous dentin graft' | `np.random.seed(42)`, then `np.random.normal(40, 6, 30)` | — | 15–29 | 15 of 15 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `table4.csv` | Table 4 as published (subject, both NB columns, difference), from the Europe PMC XML |
| `replay.py` | regenerates Table 4 with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `checks.py` | recomputes the paper's means, paired t-test and Wilcoxon test; rounding of the Difference column; ties |
| `compare.csv` | per subject and column: published value, generated value (exact), diff (published − generated) |
| `screen/` | the `rngdetect screen` input and output for the Difference column |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The authors received no specific funding for this work."
