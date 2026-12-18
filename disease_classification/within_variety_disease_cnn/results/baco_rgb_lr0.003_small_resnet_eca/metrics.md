# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.523 ± 0.041 | 0.542 ± 0.171 | 0.508 ± 0.188 | 0.461 ± 0.035 | 0.486 ± 0.063 |
| small ResNet + ECA, mean pool | 0.520 ± 0.048 | 0.490 ± 0.162 | 0.543 ± 0.174 | 0.455 ± 0.063 | 0.459 ± 0.075 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 58.0 | 49.0 | 69.4 | 71.6 |
| small ResNet + ECA, mean pool | 52.4 | 54.6 | 64.4 | 76.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.517 ± 0.012 | 0.523 ± 0.072 | 0.510 ± 0.069 | 0.560 ± 0.009 | 0.539 ± 0.041 |
| small ResNet + ECA, mean pool | 0.511 ± 0.015 | 0.397 ± 0.103 | 0.648 ± 0.124 | 0.580 ± 0.034 | 0.463 ± 0.065 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 70.6 | 64.4 | 55.4 | 57.6 |
| small ResNet + ECA, mean pool | 53.6 | 81.4 | 39.8 | 73.2 |
