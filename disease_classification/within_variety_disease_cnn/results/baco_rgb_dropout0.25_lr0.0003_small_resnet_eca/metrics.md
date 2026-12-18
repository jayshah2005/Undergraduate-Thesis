# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.498 ± 0.041 | 0.406 ± 0.204 | 0.569 ± 0.195 | 0.419 ± 0.057 | 0.394 ± 0.099 |
| small ResNet + ECA, mean pool | 0.533 ± 0.035 | 0.314 ± 0.132 | 0.699 ± 0.131 | 0.441 ± 0.053 | 0.356 ± 0.095 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 43.4 | 63.6 | 60.8 | 80.2 |
| small ResNet + ECA, mean pool | 33.6 | 73.4 | 42.4 | 98.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.525 ± 0.016 | 0.456 ± 0.048 | 0.607 ± 0.085 | 0.585 ± 0.032 | 0.510 ± 0.024 |
| small ResNet + ECA, mean pool | 0.526 ± 0.023 | 0.447 ± 0.132 | 0.619 ± 0.127 | 0.586 ± 0.028 | 0.498 ± 0.080 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 61.6 | 73.4 | 44.4 | 68.6 |
| small ResNet + ECA, mean pool | 60.4 | 74.6 | 43.0 | 70.0 |
