# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.546 ± 0.016 | 0.569 ± 0.057 | 0.525 ± 0.040 | 0.533 ± 0.015 | 0.549 ± 0.033 |
| CNN + ECA, mean pool | 0.537 ± 0.030 | 0.585 ± 0.070 | 0.491 ± 0.115 | 0.527 ± 0.032 | 0.551 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 69.4 | 52.6 | 60.8 | 67.2 |
| CNN + ECA, mean pool | 71.4 | 50.6 | 65.2 | 62.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.595 ± 0.036 | 0.452 ± 0.029 | 0.673 ± 0.047 | 0.431 ± 0.044 | 0.441 ± 0.035 |
| CNN + ECA, mean pool | 0.526 ± 0.029 | 0.509 ± 0.067 | 0.536 ± 0.056 | 0.373 ± 0.026 | 0.430 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 39.8 | 48.2 | 53.0 | 109.0 |
| CNN + ECA, mean pool | 44.8 | 43.2 | 75.2 | 86.8 |
