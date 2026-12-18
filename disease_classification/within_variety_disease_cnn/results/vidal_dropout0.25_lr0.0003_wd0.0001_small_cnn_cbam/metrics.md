# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.552 ± 0.085 | 0.415 ± 0.137 | 0.568 ± 0.110 | 0.099 ± 0.011 | 0.158 ± 0.024 |
| CNN + CBAM, mean pool | 0.393 ± 0.099 | 0.546 ± 0.157 | 0.375 ± 0.119 | 0.092 ± 0.025 | 0.157 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 10.8 | 15.2 | 96.8 | 127.2 |
| CNN + CBAM, mean pool | 14.2 | 11.8 | 140.0 | 84.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.463 ± 0.059 | 0.407 ± 0.126 | 0.590 ± 0.097 | 0.687 ± 0.022 | 0.503 ± 0.102 |
| CNN + CBAM, mean pool | 0.504 ± 0.044 | 0.498 ± 0.108 | 0.517 ± 0.102 | 0.698 ± 0.007 | 0.576 ± 0.078 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 70.4 | 102.6 | 31.6 | 45.4 |
| CNN + CBAM, mean pool | 86.2 | 86.8 | 37.2 | 39.8 |
