# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.515 ± 0.055 | 0.613 ± 0.102 | 0.441 ± 0.122 | 0.457 ± 0.045 | 0.520 ± 0.050 |
| CNN, mean pool | 0.522 ± 0.072 | 0.497 ± 0.059 | 0.540 ± 0.163 | 0.462 ± 0.062 | 0.474 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 65.6 | 41.4 | 78.8 | 62.2 |
| CNN, mean pool | 53.2 | 53.8 | 64.8 | 76.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.498 ± 0.035 | 0.474 ± 0.186 | 0.526 ± 0.163 | 0.538 ± 0.029 | 0.489 ± 0.131 |
| CNN, mean pool | 0.502 ± 0.015 | 0.467 ± 0.143 | 0.545 ± 0.157 | 0.553 ± 0.021 | 0.496 ± 0.080 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 64.0 | 71.0 | 53.6 | 59.4 |
| CNN, mean pool | 63.0 | 72.0 | 51.4 | 61.6 |
