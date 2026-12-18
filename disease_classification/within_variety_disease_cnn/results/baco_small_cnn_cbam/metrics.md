# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.550 ± 0.061 | 0.529 ± 0.169 | 0.566 ± 0.195 | 0.495 ± 0.057 | 0.492 ± 0.096 |
| CNN + CBAM, mean pool | 0.561 ± 0.056 | 0.637 ± 0.124 | 0.504 ± 0.184 | 0.505 ± 0.053 | 0.554 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 56.6 | 50.4 | 61.2 | 79.8 |
| CNN + CBAM, mean pool | 68.2 | 38.8 | 70.0 | 71.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.495 ± 0.040 | 0.468 ± 0.147 | 0.527 ± 0.096 | 0.533 ± 0.047 | 0.491 ± 0.115 |
| CNN + CBAM, mean pool | 0.498 ± 0.020 | 0.480 ± 0.108 | 0.519 ± 0.095 | 0.543 ± 0.014 | 0.505 ± 0.066 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 63.2 | 71.8 | 53.4 | 59.6 |
| CNN + CBAM, mean pool | 64.8 | 70.2 | 54.4 | 58.6 |
