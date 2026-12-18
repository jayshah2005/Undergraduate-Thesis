# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.532 ± 0.052 | 0.486 ± 0.207 | 0.567 ± 0.180 | 0.464 ± 0.067 | 0.457 ± 0.106 |
| small ResNet, mean pool | 0.519 ± 0.048 | 0.551 ± 0.178 | 0.494 ± 0.112 | 0.445 ± 0.068 | 0.487 ± 0.110 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 52.0 | 55.0 | 61.0 | 80.0 |
| small ResNet, mean pool | 59.0 | 48.0 | 71.4 | 69.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.514 ± 0.031 | 0.446 ± 0.176 | 0.595 ± 0.152 | 0.564 ± 0.024 | 0.483 ± 0.127 |
| small ResNet, mean pool | 0.531 ± 0.022 | 0.413 ± 0.038 | 0.671 ± 0.039 | 0.600 ± 0.029 | 0.489 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 60.2 | 74.8 | 45.8 | 67.2 |
| small ResNet, mean pool | 55.8 | 79.2 | 37.2 | 75.8 |
