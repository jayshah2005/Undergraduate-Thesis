# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.437 ± 0.096 | 0.423 ± 0.098 | 0.438 ± 0.117 | 0.080 ± 0.007 | 0.134 ± 0.014 |
| CNN + ECA, mean pool | 0.486 ± 0.059 | 0.431 ± 0.050 | 0.493 ± 0.071 | 0.090 ± 0.006 | 0.149 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 11.0 | 15.0 | 125.8 | 98.2 |
| CNN + ECA, mean pool | 11.2 | 14.8 | 113.6 | 110.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.513 ± 0.026 | 0.531 ± 0.065 | 0.473 ± 0.077 | 0.694 ± 0.015 | 0.599 ± 0.042 |
| CNN + ECA, mean pool | 0.525 ± 0.030 | 0.503 ± 0.063 | 0.574 ± 0.053 | 0.726 ± 0.012 | 0.592 ± 0.047 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 91.8 | 81.2 | 40.6 | 36.4 |
| CNN + ECA, mean pool | 87.0 | 86.0 | 32.8 | 44.2 |
