# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.546 ± 0.065 | 0.559 ± 0.167 | 0.536 ± 0.107 | 0.474 ± 0.060 | 0.507 ± 0.103 |
| CNN + CBAM, mean pool | 0.588 ± 0.029 | 0.622 ± 0.128 | 0.562 ± 0.070 | 0.516 ± 0.032 | 0.561 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 59.8 | 47.2 | 65.4 | 75.6 |
| CNN + CBAM, mean pool | 66.6 | 40.4 | 61.8 | 79.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.509 ± 0.025 | 0.544 ± 0.140 | 0.467 ± 0.160 | 0.552 ± 0.029 | 0.540 ± 0.063 |
| CNN + CBAM, mean pool | 0.499 ± 0.039 | 0.585 ± 0.071 | 0.396 ± 0.048 | 0.536 ± 0.033 | 0.559 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 73.4 | 61.6 | 60.2 | 52.8 |
| CNN + CBAM, mean pool | 79.0 | 56.0 | 68.2 | 44.8 |
