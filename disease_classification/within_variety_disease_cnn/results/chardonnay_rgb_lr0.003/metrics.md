# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.551 ± 0.020 | 0.387 ± 0.080 | 0.708 ± 0.083 | 0.561 ± 0.039 | 0.453 ± 0.053 |
| CNN, mean pool | 0.542 ± 0.023 | 0.518 ± 0.059 | 0.564 ± 0.076 | 0.533 ± 0.028 | 0.523 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 47.2 | 74.8 | 37.4 | 90.6 |
| CNN, mean pool | 63.2 | 58.8 | 55.8 | 72.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.630 ± 0.041 | 0.450 ± 0.115 | 0.727 ± 0.091 | 0.478 ± 0.061 | 0.457 ± 0.065 |
| CNN, mean pool | 0.624 ± 0.022 | 0.539 ± 0.077 | 0.670 ± 0.064 | 0.472 ± 0.023 | 0.500 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 39.6 | 48.4 | 44.2 | 117.8 |
| CNN, mean pool | 47.4 | 40.6 | 53.4 | 108.6 |
