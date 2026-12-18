# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.545 ± 0.023 | 0.523 ± 0.079 | 0.566 ± 0.113 | 0.539 ± 0.035 | 0.526 ± 0.029 |
| CNN + CBAM, mean pool | 0.550 ± 0.014 | 0.495 ± 0.086 | 0.602 ± 0.096 | 0.545 ± 0.021 | 0.515 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 63.8 | 58.2 | 55.6 | 72.4 |
| CNN + CBAM, mean pool | 60.4 | 61.6 | 51.0 | 77.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.574 ± 0.067 | 0.557 ± 0.088 | 0.584 ± 0.140 | 0.430 ± 0.059 | 0.480 ± 0.033 |
| CNN + CBAM, mean pool | 0.563 ± 0.064 | 0.527 ± 0.060 | 0.583 ± 0.077 | 0.410 ± 0.060 | 0.461 ± 0.059 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 49.0 | 39.0 | 67.4 | 94.6 |
| CNN + CBAM, mean pool | 46.4 | 41.6 | 67.6 | 94.4 |
