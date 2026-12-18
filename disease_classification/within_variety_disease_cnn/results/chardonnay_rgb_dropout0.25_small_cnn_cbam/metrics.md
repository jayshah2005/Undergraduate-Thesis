# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.522 ± 0.029 | 0.333 ± 0.126 | 0.702 ± 0.094 | 0.512 ± 0.047 | 0.394 ± 0.102 |
| CNN + CBAM, mean pool | 0.521 ± 0.018 | 0.318 ± 0.088 | 0.714 ± 0.091 | 0.515 ± 0.032 | 0.388 ± 0.065 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 40.6 | 81.4 | 38.2 | 89.8 |
| CNN + CBAM, mean pool | 38.8 | 83.2 | 36.6 | 91.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.618 ± 0.013 | 0.470 ± 0.096 | 0.698 ± 0.059 | 0.458 ± 0.018 | 0.460 ± 0.049 |
| CNN + CBAM, mean pool | 0.589 ± 0.054 | 0.382 ± 0.120 | 0.701 ± 0.105 | 0.414 ± 0.060 | 0.389 ± 0.081 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 41.4 | 46.6 | 49.0 | 113.0 |
| CNN + CBAM, mean pool | 33.6 | 54.4 | 48.4 | 113.6 |
