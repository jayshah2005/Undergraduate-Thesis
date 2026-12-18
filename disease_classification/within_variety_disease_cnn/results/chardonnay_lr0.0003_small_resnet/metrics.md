# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.540 ± 0.030 | 0.498 ± 0.110 | 0.580 ± 0.118 | 0.533 ± 0.036 | 0.509 ± 0.061 |
| small ResNet, mean pool | 0.561 ± 0.020 | 0.561 ± 0.059 | 0.561 ± 0.063 | 0.550 ± 0.023 | 0.554 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 60.8 | 61.2 | 53.8 | 74.2 |
| small ResNet, mean pool | 68.4 | 53.6 | 56.2 | 71.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.586 ± 0.045 | 0.384 ± 0.111 | 0.695 ± 0.126 | 0.417 ± 0.049 | 0.389 ± 0.047 |
| small ResNet, mean pool | 0.585 ± 0.022 | 0.375 ± 0.078 | 0.699 ± 0.067 | 0.404 ± 0.025 | 0.386 ± 0.046 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 33.8 | 54.2 | 49.4 | 112.6 |
| small ResNet, mean pool | 33.0 | 55.0 | 48.8 | 113.2 |
