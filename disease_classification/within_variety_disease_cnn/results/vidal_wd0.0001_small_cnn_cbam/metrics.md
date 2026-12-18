# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.484 ± 0.075 | 0.369 ± 0.111 | 0.497 ± 0.090 | 0.078 ± 0.019 | 0.129 ± 0.031 |
| CNN + CBAM, mean pool | 0.396 ± 0.019 | 0.492 ± 0.032 | 0.385 ± 0.022 | 0.085 ± 0.006 | 0.145 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 9.6 | 16.4 | 112.6 | 111.4 |
| CNN + CBAM, mean pool | 12.8 | 13.2 | 137.8 | 86.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.440 ± 0.026 | 0.333 ± 0.052 | 0.681 ± 0.052 | 0.700 ± 0.023 | 0.450 ± 0.049 |
| CNN + CBAM, mean pool | 0.495 ± 0.027 | 0.480 ± 0.052 | 0.530 ± 0.077 | 0.697 ± 0.025 | 0.567 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 57.6 | 115.4 | 24.6 | 52.4 |
| CNN + CBAM, mean pool | 83.0 | 90.0 | 36.2 | 40.8 |
