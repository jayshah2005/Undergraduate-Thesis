# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.540 ± 0.059 | 0.523 ± 0.058 | 0.553 ± 0.074 | 0.472 ± 0.056 | 0.496 ± 0.054 |
| CNN + ECA, mean pool | 0.562 ± 0.025 | 0.458 ± 0.042 | 0.641 ± 0.051 | 0.493 ± 0.030 | 0.474 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 56.0 | 51.0 | 63.0 | 78.0 |
| CNN + ECA, mean pool | 49.0 | 58.0 | 50.6 | 90.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.499 ± 0.018 | 0.456 ± 0.097 | 0.550 ± 0.091 | 0.547 ± 0.016 | 0.494 ± 0.062 |
| CNN + ECA, mean pool | 0.494 ± 0.028 | 0.431 ± 0.044 | 0.570 ± 0.085 | 0.547 ± 0.036 | 0.481 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 61.6 | 73.4 | 50.8 | 62.2 |
| CNN + ECA, mean pool | 58.2 | 76.8 | 48.6 | 64.4 |
