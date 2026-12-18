# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.510 ± 0.055 | 0.508 ± 0.071 | 0.511 ± 0.141 | 0.447 ± 0.042 | 0.471 ± 0.027 |
| small ResNet, mean pool | 0.539 ± 0.038 | 0.585 ± 0.099 | 0.504 ± 0.108 | 0.473 ± 0.031 | 0.520 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 54.4 | 52.6 | 69.0 | 72.0 |
| small ResNet, mean pool | 62.6 | 44.4 | 70.0 | 71.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.510 ± 0.016 | 0.382 ± 0.065 | 0.662 ± 0.066 | 0.575 ± 0.019 | 0.457 ± 0.047 |
| small ResNet, mean pool | 0.538 ± 0.018 | 0.455 ± 0.095 | 0.637 ± 0.086 | 0.601 ± 0.019 | 0.513 ± 0.054 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 51.6 | 83.4 | 38.2 | 74.8 |
| small ResNet, mean pool | 61.4 | 73.6 | 41.0 | 72.0 |
