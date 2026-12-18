# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.516 ± 0.060 | 0.538 ± 0.195 | 0.499 ± 0.166 | 0.445 ± 0.067 | 0.478 ± 0.111 |
| small ResNet, mean pool | 0.482 ± 0.033 | 0.499 ± 0.092 | 0.470 ± 0.125 | 0.419 ± 0.016 | 0.451 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 57.6 | 49.4 | 70.6 | 70.4 |
| small ResNet, mean pool | 53.4 | 53.6 | 74.8 | 66.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.494 ± 0.009 | 0.404 ± 0.053 | 0.600 ± 0.055 | 0.547 ± 0.011 | 0.464 ± 0.034 |
| small ResNet, mean pool | 0.513 ± 0.032 | 0.441 ± 0.115 | 0.598 ± 0.131 | 0.573 ± 0.049 | 0.490 ± 0.075 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 54.6 | 80.4 | 45.2 | 67.8 |
| small ResNet, mean pool | 59.6 | 75.4 | 45.4 | 67.6 |
