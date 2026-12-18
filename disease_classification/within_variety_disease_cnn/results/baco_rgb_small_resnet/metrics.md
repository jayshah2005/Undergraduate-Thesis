# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.527 ± 0.059 | 0.553 ± 0.239 | 0.506 ± 0.259 | 0.465 ± 0.033 | 0.480 ± 0.124 |
| small ResNet, mean pool | 0.522 ± 0.055 | 0.484 ± 0.156 | 0.550 ± 0.194 | 0.458 ± 0.049 | 0.458 ± 0.068 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 59.2 | 47.8 | 69.6 | 71.4 |
| small ResNet, mean pool | 51.8 | 55.2 | 63.4 | 77.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.519 ± 0.032 | 0.409 ± 0.119 | 0.650 ± 0.111 | 0.585 ± 0.035 | 0.472 ± 0.087 |
| small ResNet, mean pool | 0.539 ± 0.020 | 0.474 ± 0.107 | 0.616 ± 0.098 | 0.597 ± 0.019 | 0.523 ± 0.062 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 55.2 | 79.8 | 39.6 | 73.4 |
| small ResNet, mean pool | 64.0 | 71.0 | 43.4 | 69.6 |
