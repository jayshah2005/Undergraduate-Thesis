# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.536 ± 0.026 | 0.557 ± 0.187 | 0.516 ± 0.166 | 0.523 ± 0.021 | 0.524 ± 0.117 |
| CNN + ECA, mean pool | 0.559 ± 0.023 | 0.589 ± 0.085 | 0.531 ± 0.092 | 0.546 ± 0.023 | 0.564 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 68.0 | 54.0 | 62.0 | 66.0 |
| CNN + ECA, mean pool | 71.8 | 50.2 | 60.0 | 68.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.579 ± 0.039 | 0.477 ± 0.060 | 0.635 ± 0.084 | 0.420 ± 0.041 | 0.443 ± 0.025 |
| CNN + ECA, mean pool | 0.598 ± 0.037 | 0.455 ± 0.066 | 0.677 ± 0.048 | 0.434 ± 0.048 | 0.443 ± 0.050 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 42.0 | 46.0 | 59.2 | 102.8 |
| CNN + ECA, mean pool | 40.0 | 48.0 | 52.4 | 109.6 |
