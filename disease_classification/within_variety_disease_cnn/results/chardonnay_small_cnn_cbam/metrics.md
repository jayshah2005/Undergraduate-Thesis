# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.552 ± 0.015 | 0.556 ± 0.070 | 0.548 ± 0.094 | 0.542 ± 0.021 | 0.546 ± 0.025 |
| CNN + CBAM, mean pool | 0.552 ± 0.027 | 0.521 ± 0.124 | 0.581 ± 0.100 | 0.542 ± 0.031 | 0.525 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 67.8 | 54.2 | 57.8 | 70.2 |
| CNN + CBAM, mean pool | 63.6 | 58.4 | 53.6 | 74.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.563 ± 0.019 | 0.507 ± 0.080 | 0.594 ± 0.069 | 0.404 ± 0.012 | 0.447 ± 0.034 |
| CNN + CBAM, mean pool | 0.567 ± 0.044 | 0.468 ± 0.086 | 0.621 ± 0.086 | 0.404 ± 0.053 | 0.431 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 44.6 | 43.4 | 65.8 | 96.2 |
| CNN + CBAM, mean pool | 41.2 | 46.8 | 61.4 | 100.6 |
