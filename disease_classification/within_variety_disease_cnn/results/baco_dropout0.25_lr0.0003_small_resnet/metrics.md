# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.500 ± 0.064 | 0.551 ± 0.102 | 0.461 ± 0.154 | 0.442 ± 0.052 | 0.486 ± 0.052 |
| small ResNet, mean pool | 0.544 ± 0.043 | 0.426 ± 0.178 | 0.634 ± 0.154 | 0.469 ± 0.040 | 0.431 ± 0.111 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 59.0 | 48.0 | 76.0 | 65.0 |
| small ResNet, mean pool | 45.6 | 61.4 | 51.6 | 89.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.502 ± 0.017 | 0.390 ± 0.017 | 0.635 ± 0.049 | 0.562 ± 0.024 | 0.460 ± 0.010 |
| small ResNet, mean pool | 0.510 ± 0.019 | 0.532 ± 0.069 | 0.483 ± 0.089 | 0.552 ± 0.019 | 0.540 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 52.6 | 82.4 | 41.2 | 71.8 |
| small ResNet, mean pool | 71.8 | 63.2 | 58.4 | 54.6 |
