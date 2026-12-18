# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.571 ± 0.023 | 0.539 ± 0.105 | 0.602 ± 0.061 | 0.562 ± 0.017 | 0.547 ± 0.062 |
| CNN + CBAM, mean pool | 0.554 ± 0.009 | 0.548 ± 0.075 | 0.559 ± 0.057 | 0.542 ± 0.006 | 0.543 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 65.8 | 56.2 | 51.0 | 77.0 |
| CNN + CBAM, mean pool | 66.8 | 55.2 | 56.4 | 71.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.582 ± 0.070 | 0.541 ± 0.035 | 0.605 ± 0.110 | 0.435 ± 0.071 | 0.480 ± 0.045 |
| CNN + CBAM, mean pool | 0.570 ± 0.038 | 0.505 ± 0.060 | 0.605 ± 0.071 | 0.412 ± 0.036 | 0.452 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 47.6 | 40.4 | 64.0 | 98.0 |
| CNN + CBAM, mean pool | 44.4 | 43.6 | 64.0 | 98.0 |
