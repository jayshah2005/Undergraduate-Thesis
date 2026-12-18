# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.542 ± 0.026 | 0.446 ± 0.099 | 0.633 ± 0.058 | 0.534 ± 0.028 | 0.483 ± 0.063 |
| CNN + CBAM, mean pool | 0.534 ± 0.007 | 0.425 ± 0.102 | 0.637 ± 0.086 | 0.527 ± 0.006 | 0.465 ± 0.067 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 54.4 | 67.6 | 47.0 | 81.0 |
| CNN + CBAM, mean pool | 51.8 | 70.2 | 46.4 | 81.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.624 ± 0.028 | 0.470 ± 0.091 | 0.707 ± 0.051 | 0.465 ± 0.040 | 0.465 ± 0.061 |
| CNN + CBAM, mean pool | 0.609 ± 0.045 | 0.464 ± 0.148 | 0.688 ± 0.130 | 0.457 ± 0.050 | 0.445 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 41.4 | 46.6 | 47.4 | 114.6 |
| CNN + CBAM, mean pool | 40.8 | 47.2 | 50.6 | 111.4 |
