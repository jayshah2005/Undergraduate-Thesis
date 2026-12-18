# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.555 ± 0.012 | 0.539 ± 0.070 | 0.570 ± 0.059 | 0.545 ± 0.013 | 0.540 ± 0.037 |
| small ResNet, mean pool | 0.537 ± 0.027 | 0.577 ± 0.059 | 0.498 ± 0.050 | 0.523 ± 0.025 | 0.548 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 65.8 | 56.2 | 55.0 | 73.0 |
| small ResNet, mean pool | 70.4 | 51.6 | 64.2 | 63.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.592 ± 0.069 | 0.455 ± 0.089 | 0.667 ± 0.146 | 0.441 ± 0.068 | 0.439 ± 0.033 |
| small ResNet, mean pool | 0.530 ± 0.041 | 0.461 ± 0.049 | 0.567 ± 0.085 | 0.369 ± 0.024 | 0.408 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 40.0 | 48.0 | 54.0 | 108.0 |
| small ResNet, mean pool | 40.6 | 47.4 | 70.2 | 91.8 |
