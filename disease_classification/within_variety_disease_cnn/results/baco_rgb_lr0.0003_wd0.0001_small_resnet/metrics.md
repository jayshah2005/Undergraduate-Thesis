# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.490 ± 0.041 | 0.421 ± 0.196 | 0.542 ± 0.176 | 0.405 ± 0.038 | 0.398 ± 0.113 |
| small ResNet, mean pool | 0.516 ± 0.046 | 0.402 ± 0.256 | 0.603 ± 0.248 | 0.441 ± 0.037 | 0.380 ± 0.156 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 45.0 | 62.0 | 64.6 | 76.4 |
| small ResNet, mean pool | 43.0 | 64.0 | 56.0 | 85.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.518 ± 0.023 | 0.471 ± 0.134 | 0.573 ± 0.133 | 0.570 ± 0.024 | 0.507 ± 0.083 |
| small ResNet, mean pool | 0.547 ± 0.032 | 0.527 ± 0.125 | 0.570 ± 0.128 | 0.597 ± 0.037 | 0.553 ± 0.069 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 63.6 | 71.4 | 48.2 | 64.8 |
| small ResNet, mean pool | 71.2 | 63.8 | 48.6 | 64.4 |
