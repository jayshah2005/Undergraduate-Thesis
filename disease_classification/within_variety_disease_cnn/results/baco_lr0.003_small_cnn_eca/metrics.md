# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.545 ± 0.066 | 0.531 ± 0.053 | 0.556 ± 0.130 | 0.483 ± 0.055 | 0.503 ± 0.037 |
| CNN + ECA, mean pool | 0.582 ± 0.009 | 0.490 ± 0.041 | 0.652 ± 0.024 | 0.517 ± 0.010 | 0.502 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 56.8 | 50.2 | 62.6 | 78.4 |
| CNN + ECA, mean pool | 52.4 | 54.6 | 49.0 | 92.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.508 ± 0.026 | 0.450 ± 0.054 | 0.577 ± 0.041 | 0.559 ± 0.028 | 0.498 ± 0.042 |
| CNN + ECA, mean pool | 0.494 ± 0.044 | 0.397 ± 0.146 | 0.611 ± 0.092 | 0.534 ± 0.067 | 0.447 ± 0.135 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 60.8 | 74.2 | 47.8 | 65.2 |
| CNN + ECA, mean pool | 53.6 | 81.4 | 44.0 | 69.0 |
