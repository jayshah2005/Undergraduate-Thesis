# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.526 ± 0.056 | 0.490 ± 0.213 | 0.553 ± 0.251 | 0.471 ± 0.049 | 0.454 ± 0.090 |
| CNN + ECA, mean pool | 0.544 ± 0.066 | 0.542 ± 0.118 | 0.546 ± 0.153 | 0.482 ± 0.051 | 0.504 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 52.4 | 54.6 | 63.0 | 78.0 |
| CNN + ECA, mean pool | 58.0 | 49.0 | 64.0 | 77.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.502 ± 0.037 | 0.433 ± 0.156 | 0.586 ± 0.118 | 0.549 ± 0.029 | 0.474 ± 0.110 |
| CNN + ECA, mean pool | 0.483 ± 0.023 | 0.407 ± 0.085 | 0.573 ± 0.065 | 0.531 ± 0.022 | 0.458 ± 0.061 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 58.4 | 76.6 | 46.8 | 66.2 |
| CNN + ECA, mean pool | 55.0 | 80.0 | 48.2 | 64.8 |
