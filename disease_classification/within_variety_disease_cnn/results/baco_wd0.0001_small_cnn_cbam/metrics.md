# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.544 ± 0.057 | 0.514 ± 0.131 | 0.566 ± 0.136 | 0.477 ± 0.050 | 0.487 ± 0.073 |
| CNN + CBAM, mean pool | 0.507 ± 0.076 | 0.637 ± 0.079 | 0.409 ± 0.183 | 0.460 ± 0.059 | 0.528 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 55.0 | 52.0 | 61.2 | 79.8 |
| CNN + CBAM, mean pool | 68.2 | 38.8 | 83.4 | 57.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.506 ± 0.027 | 0.476 ± 0.122 | 0.542 ± 0.092 | 0.550 ± 0.020 | 0.505 ± 0.082 |
| CNN + CBAM, mean pool | 0.496 ± 0.012 | 0.477 ± 0.100 | 0.519 ± 0.117 | 0.544 ± 0.019 | 0.503 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 64.2 | 70.8 | 51.8 | 61.2 |
| CNN + CBAM, mean pool | 64.4 | 70.6 | 54.4 | 58.6 |
