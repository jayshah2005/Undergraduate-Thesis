# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.527 ± 0.060 | 0.643 ± 0.161 | 0.440 ± 0.192 | 0.469 ± 0.037 | 0.534 ± 0.070 |
| small ResNet, mean pool | 0.506 ± 0.060 | 0.462 ± 0.148 | 0.539 ± 0.198 | 0.440 ± 0.048 | 0.437 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 68.8 | 38.2 | 79.0 | 62.0 |
| small ResNet, mean pool | 49.4 | 57.6 | 65.0 | 76.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.515 ± 0.029 | 0.424 ± 0.116 | 0.625 ± 0.103 | 0.574 ± 0.034 | 0.481 ± 0.076 |
| small ResNet, mean pool | 0.555 ± 0.026 | 0.479 ± 0.107 | 0.646 ± 0.102 | 0.620 ± 0.032 | 0.534 ± 0.069 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 57.2 | 77.8 | 42.4 | 70.6 |
| small ResNet, mean pool | 64.6 | 70.4 | 40.0 | 73.0 |
