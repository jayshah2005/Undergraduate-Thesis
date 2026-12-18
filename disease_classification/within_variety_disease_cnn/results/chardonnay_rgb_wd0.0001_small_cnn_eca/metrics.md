# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.542 ± 0.016 | 0.374 ± 0.090 | 0.703 ± 0.066 | 0.544 ± 0.017 | 0.438 ± 0.074 |
| CNN + ECA, mean pool | 0.546 ± 0.015 | 0.362 ± 0.130 | 0.722 ± 0.103 | 0.554 ± 0.016 | 0.426 ± 0.105 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 45.6 | 76.4 | 38.0 | 90.0 |
| CNN + ECA, mean pool | 44.2 | 77.8 | 35.6 | 92.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.605 ± 0.011 | 0.548 ± 0.049 | 0.636 ± 0.026 | 0.449 ± 0.013 | 0.493 ± 0.025 |
| CNN + ECA, mean pool | 0.612 ± 0.049 | 0.514 ± 0.047 | 0.665 ± 0.075 | 0.459 ± 0.052 | 0.483 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 48.2 | 39.8 | 59.0 | 103.0 |
| CNN + ECA, mean pool | 45.2 | 42.8 | 54.2 | 107.8 |
