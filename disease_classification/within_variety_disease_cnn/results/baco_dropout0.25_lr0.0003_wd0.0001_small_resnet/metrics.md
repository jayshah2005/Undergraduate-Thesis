# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.502 ± 0.063 | 0.521 ± 0.139 | 0.487 ± 0.194 | 0.443 ± 0.052 | 0.469 ± 0.054 |
| small ResNet, mean pool | 0.542 ± 0.050 | 0.490 ± 0.145 | 0.582 ± 0.133 | 0.471 ± 0.044 | 0.471 ± 0.091 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 55.8 | 51.2 | 72.4 | 68.6 |
| small ResNet, mean pool | 52.4 | 54.6 | 59.0 | 82.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.505 ± 0.015 | 0.370 ± 0.052 | 0.665 ± 0.084 | 0.573 ± 0.030 | 0.447 ± 0.033 |
| small ResNet, mean pool | 0.519 ± 0.018 | 0.551 ± 0.084 | 0.480 ± 0.068 | 0.558 ± 0.011 | 0.552 ± 0.046 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 50.0 | 85.0 | 37.8 | 75.2 |
| small ResNet, mean pool | 74.4 | 60.6 | 58.8 | 54.2 |
