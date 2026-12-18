# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.531 ± 0.024 | 0.567 ± 0.070 | 0.497 ± 0.091 | 0.520 ± 0.029 | 0.540 ± 0.030 |
| CNN + CBAM, mean pool | 0.547 ± 0.030 | 0.541 ± 0.137 | 0.553 ± 0.100 | 0.534 ± 0.025 | 0.532 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 69.2 | 52.8 | 64.4 | 63.6 |
| CNN + CBAM, mean pool | 66.0 | 56.0 | 57.2 | 70.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.634 ± 0.005 | 0.443 ± 0.123 | 0.737 ± 0.067 | 0.476 ± 0.013 | 0.451 ± 0.084 |
| CNN + CBAM, mean pool | 0.626 ± 0.063 | 0.493 ± 0.088 | 0.699 ± 0.145 | 0.489 ± 0.073 | 0.481 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 39.0 | 49.0 | 42.6 | 119.4 |
| CNN + CBAM, mean pool | 43.4 | 44.6 | 48.8 | 113.2 |
