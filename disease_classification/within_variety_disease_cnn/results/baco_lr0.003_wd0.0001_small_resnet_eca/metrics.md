# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.546 ± 0.021 | 0.458 ± 0.104 | 0.613 ± 0.079 | 0.471 ± 0.030 | 0.460 ± 0.068 |
| small ResNet + ECA, mean pool | 0.530 ± 0.041 | 0.561 ± 0.156 | 0.506 ± 0.111 | 0.460 ± 0.041 | 0.500 ± 0.079 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 49.0 | 58.0 | 54.6 | 86.4 |
| small ResNet + ECA, mean pool | 60.0 | 47.0 | 69.6 | 71.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.515 ± 0.016 | 0.548 ± 0.118 | 0.476 ± 0.129 | 0.557 ± 0.017 | 0.547 ± 0.057 |
| small ResNet + ECA, mean pool | 0.499 ± 0.020 | 0.436 ± 0.139 | 0.575 ± 0.147 | 0.551 ± 0.026 | 0.477 ± 0.085 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 74.0 | 61.0 | 59.2 | 53.8 |
| small ResNet + ECA, mean pool | 58.8 | 76.2 | 48.0 | 65.0 |
