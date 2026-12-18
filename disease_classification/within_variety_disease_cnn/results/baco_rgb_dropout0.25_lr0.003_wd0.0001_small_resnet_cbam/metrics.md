# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.522 ± 0.076 | 0.546 ± 0.136 | 0.504 ± 0.141 | 0.458 ± 0.072 | 0.493 ± 0.082 |
| small ResNet + CBAM, mean pool | 0.504 ± 0.055 | 0.353 ± 0.194 | 0.618 ± 0.162 | 0.405 ± 0.077 | 0.361 ± 0.134 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 58.4 | 48.6 | 70.0 | 71.0 |
| small ResNet + CBAM, mean pool | 37.8 | 69.2 | 53.8 | 87.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.518 ± 0.017 | 0.483 ± 0.081 | 0.559 ± 0.085 | 0.568 ± 0.018 | 0.519 ± 0.046 |
| small ResNet + CBAM, mean pool | 0.521 ± 0.026 | 0.461 ± 0.125 | 0.593 ± 0.100 | 0.573 ± 0.019 | 0.504 ± 0.084 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 65.2 | 69.8 | 49.8 | 63.2 |
| small ResNet + CBAM, mean pool | 62.2 | 72.8 | 46.0 | 67.0 |
