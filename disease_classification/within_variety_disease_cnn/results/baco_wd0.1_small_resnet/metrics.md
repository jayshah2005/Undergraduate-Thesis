# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.556 ± 0.024 | 0.475 ± 0.178 | 0.618 ± 0.100 | 0.474 ± 0.048 | 0.464 ± 0.129 |
| small ResNet, mean pool | 0.546 ± 0.062 | 0.475 ± 0.145 | 0.600 ± 0.148 | 0.477 ± 0.056 | 0.467 ± 0.089 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 50.8 | 56.2 | 53.8 | 87.2 |
| small ResNet, mean pool | 50.8 | 56.2 | 56.4 | 84.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.510 ± 0.026 | 0.517 ± 0.115 | 0.501 ± 0.148 | 0.557 ± 0.031 | 0.529 ± 0.062 |
| small ResNet, mean pool | 0.492 ± 0.022 | 0.450 ± 0.091 | 0.542 ± 0.071 | 0.538 ± 0.023 | 0.487 ± 0.066 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 69.8 | 65.2 | 56.4 | 56.6 |
| small ResNet, mean pool | 60.8 | 74.2 | 51.8 | 61.2 |
