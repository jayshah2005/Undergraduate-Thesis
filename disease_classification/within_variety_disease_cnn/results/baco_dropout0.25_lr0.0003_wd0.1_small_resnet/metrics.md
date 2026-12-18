# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.496 ± 0.069 | 0.542 ± 0.108 | 0.461 ± 0.187 | 0.441 ± 0.051 | 0.479 ± 0.038 |
| small ResNet, mean pool | 0.539 ± 0.036 | 0.464 ± 0.124 | 0.596 ± 0.104 | 0.464 ± 0.037 | 0.458 ± 0.081 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58.0 | 49.0 | 76.0 | 65.0 |
| small ResNet, mean pool | 49.6 | 57.4 | 57.0 | 84.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.509 ± 0.008 | 0.391 ± 0.018 | 0.650 ± 0.030 | 0.572 ± 0.014 | 0.464 ± 0.011 |
| small ResNet, mean pool | 0.513 ± 0.022 | 0.553 ± 0.095 | 0.465 ± 0.086 | 0.552 ± 0.017 | 0.549 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 52.8 | 82.2 | 39.6 | 73.4 |
| small ResNet, mean pool | 74.6 | 60.4 | 60.4 | 52.6 |
