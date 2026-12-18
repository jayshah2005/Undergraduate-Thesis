# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.538 ± 0.049 | 0.499 ± 0.078 | 0.567 ± 0.133 | 0.473 ± 0.039 | 0.481 ± 0.029 |
| CNN + ECA, mean pool | 0.519 ± 0.048 | 0.650 ± 0.186 | 0.418 ± 0.224 | 0.467 ± 0.030 | 0.530 ± 0.054 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 53.4 | 53.6 | 61.0 | 80.0 |
| CNN + ECA, mean pool | 69.6 | 37.4 | 82.0 | 59.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.518 ± 0.035 | 0.499 ± 0.108 | 0.540 ± 0.105 | 0.565 ± 0.034 | 0.525 ± 0.071 |
| CNN + ECA, mean pool | 0.494 ± 0.033 | 0.465 ± 0.160 | 0.527 ± 0.209 | 0.550 ± 0.054 | 0.489 ± 0.081 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 67.4 | 67.6 | 52.0 | 61.0 |
| CNN + ECA, mean pool | 62.8 | 72.2 | 53.4 | 59.6 |
