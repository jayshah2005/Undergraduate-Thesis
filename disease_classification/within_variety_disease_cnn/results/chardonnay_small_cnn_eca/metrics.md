# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.563 ± 0.022 | 0.554 ± 0.073 | 0.572 ± 0.107 | 0.556 ± 0.030 | 0.552 ± 0.024 |
| CNN + ECA, mean pool | 0.545 ± 0.027 | 0.603 ± 0.041 | 0.489 ± 0.066 | 0.531 ± 0.026 | 0.564 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 67.6 | 54.4 | 54.8 | 73.2 |
| CNN + ECA, mean pool | 73.6 | 48.4 | 65.4 | 62.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.604 ± 0.037 | 0.384 ± 0.099 | 0.723 ± 0.095 | 0.435 ± 0.041 | 0.401 ± 0.060 |
| CNN + ECA, mean pool | 0.517 ± 0.056 | 0.550 ± 0.104 | 0.499 ± 0.139 | 0.377 ± 0.024 | 0.443 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 33.8 | 54.2 | 44.8 | 117.2 |
| CNN + ECA, mean pool | 48.4 | 39.6 | 81.2 | 80.8 |
