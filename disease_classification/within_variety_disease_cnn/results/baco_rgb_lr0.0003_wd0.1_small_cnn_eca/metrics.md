# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.493 ± 0.064 | 0.221 ± 0.178 | 0.699 ± 0.170 | 0.339 ± 0.109 | 0.241 ± 0.178 |
| CNN + ECA, mean pool | 0.449 ± 0.050 | 0.387 ± 0.146 | 0.496 ± 0.188 | 0.372 ± 0.035 | 0.366 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 23.6 | 83.4 | 42.4 | 98.6 |
| CNN + ECA, mean pool | 41.4 | 65.6 | 71.0 | 70.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.488 ± 0.014 | 0.345 ± 0.071 | 0.658 ± 0.100 | 0.551 ± 0.028 | 0.420 ± 0.045 |
| CNN + ECA, mean pool | 0.499 ± 0.012 | 0.366 ± 0.099 | 0.658 ± 0.110 | 0.564 ± 0.016 | 0.437 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 46.6 | 88.4 | 38.6 | 74.4 |
| CNN + ECA, mean pool | 49.4 | 85.6 | 38.6 | 74.4 |
