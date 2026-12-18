# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.552 ± 0.025 | 0.512 ± 0.173 | 0.582 ± 0.116 | 0.475 ± 0.040 | 0.483 ± 0.111 |
| small ResNet, mean pool | 0.544 ± 0.052 | 0.465 ± 0.084 | 0.603 ± 0.096 | 0.473 ± 0.052 | 0.466 ± 0.060 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 54.8 | 52.2 | 59.0 | 82.0 |
| small ResNet, mean pool | 49.8 | 57.2 | 56.0 | 85.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.499 ± 0.009 | 0.439 ± 0.077 | 0.572 ± 0.106 | 0.553 ± 0.021 | 0.485 ± 0.043 |
| small ResNet, mean pool | 0.486 ± 0.033 | 0.416 ± 0.121 | 0.570 ± 0.106 | 0.531 ± 0.047 | 0.461 ± 0.096 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 59.2 | 75.8 | 48.4 | 64.6 |
| small ResNet, mean pool | 56.2 | 78.8 | 48.6 | 64.4 |
