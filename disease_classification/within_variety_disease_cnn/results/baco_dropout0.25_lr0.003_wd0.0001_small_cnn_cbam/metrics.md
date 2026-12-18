# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.580 ± 0.016 | 0.628 ± 0.129 | 0.543 ± 0.074 | 0.508 ± 0.018 | 0.558 ± 0.067 |
| CNN + CBAM, mean pool | 0.540 ± 0.048 | 0.475 ± 0.123 | 0.589 ± 0.138 | 0.472 ± 0.043 | 0.465 ± 0.062 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 67.2 | 39.8 | 64.4 | 76.6 |
| CNN + CBAM, mean pool | 50.8 | 56.2 | 58.0 | 83.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.512 ± 0.016 | 0.403 ± 0.179 | 0.642 ± 0.183 | 0.582 ± 0.029 | 0.455 ± 0.117 |
| CNN + CBAM, mean pool | 0.507 ± 0.026 | 0.437 ± 0.157 | 0.591 ± 0.135 | 0.559 ± 0.016 | 0.479 ± 0.101 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 54.4 | 80.6 | 40.4 | 72.6 |
| CNN + CBAM, mean pool | 59.0 | 76.0 | 46.2 | 66.8 |
