# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.536 ± 0.053 | 0.531 ± 0.098 | 0.540 ± 0.097 | 0.469 ± 0.051 | 0.495 ± 0.058 |
| CNN + ECA, mean pool | 0.562 ± 0.034 | 0.538 ± 0.147 | 0.580 ± 0.108 | 0.493 ± 0.032 | 0.507 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 56.8 | 50.2 | 64.8 | 76.2 |
| CNN + ECA, mean pool | 57.6 | 49.4 | 59.2 | 81.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.495 ± 0.030 | 0.437 ± 0.120 | 0.565 ± 0.089 | 0.541 ± 0.031 | 0.478 ± 0.086 |
| CNN + ECA, mean pool | 0.514 ± 0.033 | 0.470 ± 0.171 | 0.566 ± 0.139 | 0.559 ± 0.029 | 0.499 ± 0.109 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 59.0 | 76.0 | 49.2 | 63.8 |
| CNN + ECA, mean pool | 63.4 | 71.6 | 49.0 | 64.0 |
