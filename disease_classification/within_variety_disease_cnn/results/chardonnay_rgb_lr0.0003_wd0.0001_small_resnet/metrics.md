# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.562 ± 0.026 | 0.484 ± 0.060 | 0.637 ± 0.086 | 0.564 ± 0.037 | 0.518 ± 0.031 |
| small ResNet, mean pool | 0.554 ± 0.013 | 0.477 ± 0.018 | 0.627 ± 0.037 | 0.550 ± 0.017 | 0.510 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 59.0 | 63.0 | 46.4 | 81.6 |
| small ResNet, mean pool | 58.2 | 63.8 | 47.8 | 80.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.606 ± 0.062 | 0.473 ± 0.049 | 0.679 ± 0.109 | 0.454 ± 0.065 | 0.460 ± 0.037 |
| small ResNet, mean pool | 0.562 ± 0.043 | 0.539 ± 0.066 | 0.575 ± 0.090 | 0.412 ± 0.037 | 0.464 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 41.6 | 46.4 | 52.0 | 110.0 |
| small ResNet, mean pool | 47.4 | 40.6 | 68.8 | 93.2 |
