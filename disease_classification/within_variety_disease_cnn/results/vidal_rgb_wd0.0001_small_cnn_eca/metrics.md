# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.665 ± 0.116 | 0.246 ± 0.107 | 0.713 ± 0.136 | 0.106 ± 0.072 | 0.140 ± 0.066 |
| CNN + ECA, mean pool | 0.534 ± 0.102 | 0.385 ± 0.144 | 0.552 ± 0.126 | 0.089 ± 0.022 | 0.143 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 6.4 | 19.6 | 64.2 | 159.8 |
| CNN + ECA, mean pool | 10.0 | 16.0 | 100.4 | 123.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.463 ± 0.025 | 0.383 ± 0.054 | 0.644 ± 0.103 | 0.710 ± 0.038 | 0.495 ± 0.043 |
| CNN + ECA, mean pool | 0.459 ± 0.016 | 0.387 ± 0.041 | 0.621 ± 0.053 | 0.697 ± 0.015 | 0.497 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 66.2 | 106.8 | 27.4 | 49.6 |
| CNN + ECA, mean pool | 67.0 | 106.0 | 29.2 | 47.8 |
