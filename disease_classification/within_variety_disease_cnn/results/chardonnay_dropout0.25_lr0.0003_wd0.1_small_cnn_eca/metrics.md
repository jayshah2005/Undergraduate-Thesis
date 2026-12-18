# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.539 ± 0.019 | 0.611 ± 0.051 | 0.470 ± 0.078 | 0.526 ± 0.022 | 0.564 ± 0.016 |
| CNN + ECA, mean pool | 0.538 ± 0.020 | 0.598 ± 0.062 | 0.480 ± 0.087 | 0.525 ± 0.023 | 0.557 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 74.6 | 47.4 | 67.8 | 60.2 |
| CNN + ECA, mean pool | 73.0 | 49.0 | 66.6 | 61.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.580 ± 0.042 | 0.380 ± 0.089 | 0.689 ± 0.107 | 0.404 ± 0.040 | 0.385 ± 0.041 |
| CNN + ECA, mean pool | 0.520 ± 0.027 | 0.439 ± 0.058 | 0.564 ± 0.057 | 0.354 ± 0.022 | 0.390 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 33.4 | 54.6 | 50.4 | 111.6 |
| CNN + ECA, mean pool | 38.6 | 49.4 | 70.6 | 91.4 |
