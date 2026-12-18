# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.511 ± 0.045 | 0.321 ± 0.160 | 0.655 ± 0.175 | 0.427 ± 0.058 | 0.344 ± 0.110 |
| small ResNet, mean pool | 0.557 ± 0.035 | 0.295 ± 0.198 | 0.756 ± 0.197 | 0.512 ± 0.093 | 0.332 ± 0.155 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 34.4 | 72.6 | 48.6 | 92.4 |
| small ResNet, mean pool | 31.6 | 75.4 | 34.4 | 106.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.546 ± 0.007 | 0.533 ± 0.056 | 0.561 ± 0.056 | 0.593 ± 0.008 | 0.560 ± 0.028 |
| small ResNet, mean pool | 0.527 ± 0.016 | 0.535 ± 0.136 | 0.519 ± 0.144 | 0.573 ± 0.018 | 0.544 ± 0.075 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 72.0 | 63.0 | 49.6 | 63.4 |
| small ResNet, mean pool | 72.2 | 62.8 | 54.4 | 58.6 |
