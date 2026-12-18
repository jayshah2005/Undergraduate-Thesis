# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.558 ± 0.029 | 0.549 ± 0.090 | 0.566 ± 0.114 | 0.550 ± 0.033 | 0.545 ± 0.042 |
| CNN + CBAM, mean pool | 0.539 ± 0.023 | 0.539 ± 0.123 | 0.539 ± 0.122 | 0.529 ± 0.028 | 0.528 ± 0.064 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 67.0 | 55.0 | 55.6 | 72.4 |
| CNN + CBAM, mean pool | 65.8 | 56.2 | 59.0 | 69.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.566 ± 0.049 | 0.516 ± 0.068 | 0.593 ± 0.092 | 0.412 ± 0.047 | 0.455 ± 0.035 |
| CNN + CBAM, mean pool | 0.567 ± 0.073 | 0.436 ± 0.120 | 0.638 ± 0.173 | 0.409 ± 0.049 | 0.411 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 45.4 | 42.6 | 66.0 | 96.0 |
| CNN + CBAM, mean pool | 38.4 | 49.6 | 58.6 | 103.4 |
