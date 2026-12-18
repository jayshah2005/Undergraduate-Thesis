# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.551 ± 0.135 | 0.346 ± 0.178 | 0.575 ± 0.169 | 0.086 ± 0.018 | 0.135 ± 0.030 |
| small ResNet, mean pool | 0.532 ± 0.162 | 0.315 ± 0.152 | 0.557 ± 0.197 | 0.075 ± 0.018 | 0.119 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 9.0 | 17.0 | 95.2 | 128.8 |
| small ResNet, mean pool | 8.2 | 17.8 | 99.2 | 124.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.474 ± 0.034 | 0.431 ± 0.051 | 0.569 ± 0.046 | 0.691 ± 0.028 | 0.530 ± 0.045 |
| small ResNet, mean pool | 0.471 ± 0.009 | 0.435 ± 0.020 | 0.553 ± 0.065 | 0.687 ± 0.021 | 0.532 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 74.6 | 98.4 | 33.2 | 43.8 |
| small ResNet, mean pool | 75.2 | 97.8 | 34.4 | 42.6 |
