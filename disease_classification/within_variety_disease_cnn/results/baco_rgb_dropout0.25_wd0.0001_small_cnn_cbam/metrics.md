# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.511 ± 0.076 | 0.479 ± 0.255 | 0.536 ± 0.155 | 0.420 ± 0.088 | 0.432 ± 0.170 |
| CNN + CBAM, mean pool | 0.501 ± 0.063 | 0.477 ± 0.233 | 0.519 ± 0.259 | 0.436 ± 0.061 | 0.434 ± 0.099 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 51.2 | 55.8 | 65.4 | 75.6 |
| CNN + CBAM, mean pool | 51.0 | 56.0 | 67.8 | 73.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.504 ± 0.008 | 0.351 ± 0.097 | 0.687 ± 0.116 | 0.578 ± 0.023 | 0.429 ± 0.065 |
| CNN + CBAM, mean pool | 0.487 ± 0.017 | 0.403 ± 0.072 | 0.588 ± 0.050 | 0.537 ± 0.018 | 0.458 ± 0.054 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 47.4 | 87.6 | 35.4 | 77.6 |
| CNN + CBAM, mean pool | 54.4 | 80.6 | 46.6 | 66.4 |
