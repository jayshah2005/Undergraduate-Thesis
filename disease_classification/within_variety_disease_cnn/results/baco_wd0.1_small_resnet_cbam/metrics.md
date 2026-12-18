# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.569 ± 0.042 | 0.593 ± 0.137 | 0.552 ± 0.135 | 0.504 ± 0.034 | 0.537 ± 0.062 |
| small ResNet + CBAM, mean pool | 0.501 ± 0.069 | 0.544 ± 0.043 | 0.468 ± 0.143 | 0.445 ± 0.059 | 0.486 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 63.4 | 43.6 | 63.2 | 77.8 |
| small ResNet + CBAM, mean pool | 58.2 | 48.8 | 75.0 | 66.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.506 ± 0.012 | 0.401 ± 0.136 | 0.632 ± 0.161 | 0.577 ± 0.041 | 0.458 ± 0.089 |
| small ResNet + CBAM, mean pool | 0.493 ± 0.017 | 0.370 ± 0.127 | 0.639 ± 0.134 | 0.552 ± 0.020 | 0.434 ± 0.082 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 54.2 | 80.8 | 41.6 | 71.4 |
| small ResNet + CBAM, mean pool | 50.0 | 85.0 | 40.8 | 72.2 |
