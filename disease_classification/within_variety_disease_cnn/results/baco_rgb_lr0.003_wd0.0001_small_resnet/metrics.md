# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.534 ± 0.017 | 0.550 ± 0.148 | 0.522 ± 0.127 | 0.466 ± 0.016 | 0.497 ± 0.068 |
| small ResNet, mean pool | 0.521 ± 0.031 | 0.553 ± 0.135 | 0.496 ± 0.093 | 0.452 ± 0.034 | 0.494 ± 0.069 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58.8 | 48.2 | 67.4 | 73.6 |
| small ResNet, mean pool | 59.2 | 47.8 | 71.0 | 70.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.528 ± 0.018 | 0.452 ± 0.101 | 0.619 ± 0.092 | 0.588 ± 0.016 | 0.506 ± 0.062 |
| small ResNet, mean pool | 0.551 ± 0.017 | 0.462 ± 0.113 | 0.657 ± 0.105 | 0.621 ± 0.027 | 0.522 ± 0.070 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 61.0 | 74.0 | 43.0 | 70.0 |
| small ResNet, mean pool | 62.4 | 72.6 | 38.8 | 74.2 |
