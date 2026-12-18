# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.495 ± 0.051 | 0.396 ± 0.176 | 0.570 ± 0.147 | 0.407 ± 0.067 | 0.391 ± 0.107 |
| CNN + ECA, mean pool | 0.502 ± 0.023 | 0.340 ± 0.073 | 0.626 ± 0.057 | 0.406 ± 0.038 | 0.368 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 42.4 | 64.6 | 60.6 | 80.4 |
| CNN + ECA, mean pool | 36.4 | 70.6 | 52.8 | 88.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.487 ± 0.017 | 0.373 ± 0.078 | 0.623 ± 0.065 | 0.540 ± 0.019 | 0.439 ± 0.058 |
| CNN + ECA, mean pool | 0.500 ± 0.009 | 0.326 ± 0.058 | 0.708 ± 0.073 | 0.574 ± 0.024 | 0.413 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 50.4 | 84.6 | 42.6 | 70.4 |
| CNN + ECA, mean pool | 44.0 | 91.0 | 33.0 | 80.0 |
