# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.551 ± 0.031 | 0.589 ± 0.128 | 0.516 ± 0.097 | 0.536 ± 0.026 | 0.556 ± 0.063 |
| CNN + ECA, mean pool | 0.540 ± 0.026 | 0.607 ± 0.050 | 0.477 ± 0.090 | 0.527 ± 0.026 | 0.562 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 71.8 | 50.2 | 62.0 | 66.0 |
| CNN + ECA, mean pool | 74.0 | 48.0 | 67.0 | 61.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.555 ± 0.092 | 0.489 ± 0.089 | 0.591 ± 0.183 | 0.412 ± 0.075 | 0.437 ± 0.033 |
| CNN + ECA, mean pool | 0.602 ± 0.056 | 0.461 ± 0.101 | 0.679 ± 0.140 | 0.453 ± 0.054 | 0.447 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 43.0 | 45.0 | 66.2 | 95.8 |
| CNN + ECA, mean pool | 40.6 | 47.4 | 52.0 | 110.0 |
