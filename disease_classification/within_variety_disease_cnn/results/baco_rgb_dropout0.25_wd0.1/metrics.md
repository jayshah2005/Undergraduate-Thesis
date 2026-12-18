# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.493 ± 0.080 | 0.475 ± 0.156 | 0.506 ± 0.146 | 0.423 ± 0.073 | 0.440 ± 0.097 |
| CNN, mean pool | 0.453 ± 0.061 | 0.325 ± 0.051 | 0.550 ± 0.121 | 0.359 ± 0.053 | 0.339 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 50.8 | 56.2 | 69.6 | 71.4 |
| CNN, mean pool | 34.8 | 72.2 | 63.4 | 77.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.496 ± 0.027 | 0.462 ± 0.103 | 0.536 ± 0.072 | 0.541 ± 0.022 | 0.495 ± 0.068 |
| CNN, mean pool | 0.518 ± 0.014 | 0.419 ± 0.156 | 0.635 ± 0.167 | 0.586 ± 0.027 | 0.473 ± 0.101 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 62.4 | 72.6 | 52.4 | 60.6 |
| CNN, mean pool | 56.6 | 78.4 | 41.2 | 71.8 |
