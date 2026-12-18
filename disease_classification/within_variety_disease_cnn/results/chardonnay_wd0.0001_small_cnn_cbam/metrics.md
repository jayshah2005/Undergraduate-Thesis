# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.552 ± 0.017 | 0.582 ± 0.098 | 0.523 ± 0.075 | 0.537 ± 0.015 | 0.556 ± 0.054 |
| CNN + CBAM, mean pool | 0.545 ± 0.029 | 0.523 ± 0.189 | 0.566 ± 0.182 | 0.539 ± 0.028 | 0.511 ± 0.125 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 71.0 | 51.0 | 61.0 | 67.0 |
| CNN + CBAM, mean pool | 63.8 | 58.2 | 55.6 | 72.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.534 ± 0.047 | 0.550 ± 0.050 | 0.525 ± 0.098 | 0.390 ± 0.030 | 0.454 ± 0.007 |
| CNN + CBAM, mean pool | 0.568 ± 0.056 | 0.489 ± 0.028 | 0.611 ± 0.077 | 0.411 ± 0.063 | 0.445 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 48.4 | 39.6 | 77.0 | 85.0 |
| CNN + CBAM, mean pool | 43.0 | 45.0 | 63.0 | 99.0 |
