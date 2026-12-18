# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.533 ± 0.027 | 0.582 ± 0.052 | 0.486 ± 0.073 | 0.520 ± 0.029 | 0.548 ± 0.026 |
| CNN + ECA, mean pool | 0.536 ± 0.019 | 0.598 ± 0.067 | 0.477 ± 0.092 | 0.524 ± 0.023 | 0.556 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 71.0 | 51.0 | 65.8 | 62.2 |
| CNN + ECA, mean pool | 73.0 | 49.0 | 67.0 | 61.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.580 ± 0.040 | 0.368 ± 0.087 | 0.695 ± 0.100 | 0.401 ± 0.040 | 0.378 ± 0.042 |
| CNN + ECA, mean pool | 0.515 ± 0.023 | 0.470 ± 0.065 | 0.540 ± 0.040 | 0.356 ± 0.027 | 0.405 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 32.4 | 55.6 | 49.4 | 112.6 |
| CNN + ECA, mean pool | 41.4 | 46.6 | 74.6 | 87.4 |
