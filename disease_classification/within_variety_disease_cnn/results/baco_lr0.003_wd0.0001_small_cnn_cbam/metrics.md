# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.537 ± 0.068 | 0.658 ± 0.105 | 0.445 ± 0.183 | 0.482 ± 0.048 | 0.550 ± 0.033 |
| CNN + CBAM, mean pool | 0.542 ± 0.049 | 0.533 ± 0.102 | 0.549 ± 0.107 | 0.475 ± 0.045 | 0.498 ± 0.056 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 70.4 | 36.6 | 78.2 | 62.8 |
| CNN + CBAM, mean pool | 57.0 | 50.0 | 63.6 | 77.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.491 ± 0.021 | 0.393 ± 0.151 | 0.609 ± 0.162 | 0.547 ± 0.024 | 0.443 ± 0.105 |
| CNN + CBAM, mean pool | 0.503 ± 0.019 | 0.439 ± 0.059 | 0.581 ± 0.048 | 0.555 ± 0.020 | 0.488 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 53.0 | 82.0 | 44.2 | 68.8 |
| CNN + CBAM, mean pool | 59.2 | 75.8 | 47.4 | 65.6 |
