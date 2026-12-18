# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.541 ± 0.059 | 0.510 ± 0.149 | 0.565 ± 0.146 | 0.474 ± 0.048 | 0.483 ± 0.079 |
| CNN, mean pool | 0.500 ± 0.066 | 0.602 ± 0.078 | 0.423 ± 0.103 | 0.444 ± 0.053 | 0.509 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 54.6 | 52.4 | 61.4 | 79.6 |
| CNN, mean pool | 64.4 | 42.6 | 81.4 | 59.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.506 ± 0.020 | 0.510 ± 0.127 | 0.503 ± 0.120 | 0.550 ± 0.017 | 0.523 ± 0.069 |
| CNN, mean pool | 0.502 ± 0.032 | 0.470 ± 0.141 | 0.542 ± 0.108 | 0.545 ± 0.027 | 0.497 ± 0.101 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 68.8 | 66.2 | 56.2 | 56.8 |
| CNN, mean pool | 63.4 | 71.6 | 51.8 | 61.2 |
