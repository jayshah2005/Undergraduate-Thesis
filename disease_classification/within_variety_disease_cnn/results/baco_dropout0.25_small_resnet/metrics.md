# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.557 ± 0.060 | 0.634 ± 0.064 | 0.499 ± 0.108 | 0.493 ± 0.048 | 0.553 ± 0.044 |
| small ResNet, mean pool | 0.529 ± 0.054 | 0.499 ± 0.103 | 0.552 ± 0.125 | 0.461 ± 0.043 | 0.475 ± 0.059 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 67.8 | 39.2 | 70.6 | 70.4 |
| small ResNet, mean pool | 53.4 | 53.6 | 63.2 | 77.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.502 ± 0.021 | 0.434 ± 0.128 | 0.584 ± 0.133 | 0.555 ± 0.024 | 0.478 ± 0.089 |
| small ResNet, mean pool | 0.490 ± 0.016 | 0.484 ± 0.166 | 0.496 ± 0.166 | 0.533 ± 0.010 | 0.495 ± 0.106 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58.6 | 76.4 | 47.0 | 66.0 |
| small ResNet, mean pool | 65.4 | 69.6 | 57.0 | 56.0 |
