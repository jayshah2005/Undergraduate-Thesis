# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.510 ± 0.051 | 0.621 ± 0.046 | 0.426 ± 0.078 | 0.452 ± 0.042 | 0.522 ± 0.040 |
| CNN, mean pool | 0.510 ± 0.037 | 0.593 ± 0.121 | 0.448 ± 0.073 | 0.446 ± 0.035 | 0.507 ± 0.068 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 66.4 | 40.6 | 81.0 | 60.0 |
| CNN, mean pool | 63.4 | 43.6 | 77.8 | 63.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.508 ± 0.031 | 0.437 ± 0.085 | 0.593 ± 0.068 | 0.561 ± 0.031 | 0.489 ± 0.058 |
| CNN, mean pool | 0.500 ± 0.021 | 0.487 ± 0.149 | 0.515 ± 0.153 | 0.548 ± 0.023 | 0.506 ± 0.080 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 59.0 | 76.0 | 46.0 | 67.0 |
| CNN, mean pool | 65.8 | 69.2 | 54.8 | 58.2 |
