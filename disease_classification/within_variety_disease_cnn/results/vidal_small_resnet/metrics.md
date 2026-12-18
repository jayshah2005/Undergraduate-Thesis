# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.530 ± 0.090 | 0.400 ± 0.162 | 0.545 ± 0.116 | 0.091 ± 0.017 | 0.147 ± 0.032 |
| small ResNet, mean pool | 0.472 ± 0.136 | 0.492 ± 0.129 | 0.470 ± 0.156 | 0.101 ± 0.033 | 0.166 ± 0.049 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 10.4 | 15.6 | 102.0 | 122.0 |
| small ResNet, mean pool | 12.8 | 13.2 | 118.8 | 105.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.467 ± 0.048 | 0.392 ± 0.124 | 0.636 ± 0.125 | 0.709 ± 0.010 | 0.494 ± 0.111 |
| small ResNet, mean pool | 0.493 ± 0.024 | 0.440 ± 0.055 | 0.610 ± 0.091 | 0.720 ± 0.030 | 0.544 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 67.8 | 105.2 | 28.0 | 49.0 |
| small ResNet, mean pool | 76.2 | 96.8 | 30.0 | 47.0 |
