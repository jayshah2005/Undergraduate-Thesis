# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.553 ± 0.024 | 0.515 ± 0.054 | 0.589 ± 0.072 | 0.546 ± 0.028 | 0.528 ± 0.030 |
| CNN + CBAM, mean pool | 0.538 ± 0.021 | 0.590 ± 0.059 | 0.487 ± 0.081 | 0.525 ± 0.022 | 0.554 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 62.8 | 59.2 | 52.6 | 75.4 |
| CNN + CBAM, mean pool | 72.0 | 50.0 | 65.6 | 62.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.626 ± 0.039 | 0.398 ± 0.116 | 0.751 ± 0.075 | 0.464 ± 0.060 | 0.422 ± 0.085 |
| CNN + CBAM, mean pool | 0.581 ± 0.067 | 0.468 ± 0.069 | 0.642 ± 0.138 | 0.433 ± 0.084 | 0.441 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 35.0 | 53.0 | 40.4 | 121.6 |
| CNN + CBAM, mean pool | 41.2 | 46.8 | 58.0 | 104.0 |
