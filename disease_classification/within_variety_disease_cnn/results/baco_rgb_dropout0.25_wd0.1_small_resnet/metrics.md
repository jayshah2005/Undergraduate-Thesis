# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.502 ± 0.062 | 0.591 ± 0.205 | 0.434 ± 0.223 | 0.447 ± 0.057 | 0.496 ± 0.079 |
| small ResNet, mean pool | 0.525 ± 0.030 | 0.583 ± 0.212 | 0.481 ± 0.152 | 0.452 ± 0.049 | 0.500 ± 0.114 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 63.2 | 43.8 | 79.8 | 61.2 |
| small ResNet, mean pool | 62.4 | 44.6 | 73.2 | 67.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.514 ± 0.033 | 0.401 ± 0.111 | 0.648 ± 0.102 | 0.576 ± 0.045 | 0.467 ± 0.076 |
| small ResNet, mean pool | 0.529 ± 0.016 | 0.459 ± 0.072 | 0.612 ± 0.100 | 0.589 ± 0.027 | 0.513 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 54.2 | 80.8 | 39.8 | 73.2 |
| small ResNet, mean pool | 62.0 | 73.0 | 43.8 | 69.2 |
