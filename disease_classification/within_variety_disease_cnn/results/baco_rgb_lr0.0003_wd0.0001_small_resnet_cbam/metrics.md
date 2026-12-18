# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.510 ± 0.049 | 0.258 ± 0.144 | 0.702 ± 0.121 | 0.387 ± 0.111 | 0.297 ± 0.135 |
| small ResNet + CBAM, mean pool | 0.491 ± 0.034 | 0.462 ± 0.255 | 0.513 ± 0.164 | 0.388 ± 0.108 | 0.409 ± 0.175 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 27.6 | 79.4 | 42.0 | 99.0 |
| small ResNet + CBAM, mean pool | 49.4 | 57.6 | 68.6 | 72.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.498 ± 0.034 | 0.335 ± 0.053 | 0.692 ± 0.030 | 0.563 ± 0.047 | 0.419 ± 0.054 |
| small ResNet + CBAM, mean pool | 0.523 ± 0.032 | 0.404 ± 0.081 | 0.664 ± 0.112 | 0.595 ± 0.053 | 0.477 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 45.2 | 89.8 | 34.8 | 78.2 |
| small ResNet + CBAM, mean pool | 54.6 | 80.4 | 38.0 | 75.0 |
