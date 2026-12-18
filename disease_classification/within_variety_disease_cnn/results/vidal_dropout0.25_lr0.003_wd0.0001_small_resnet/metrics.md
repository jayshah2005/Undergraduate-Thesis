# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.490 ± 0.066 | 0.292 ± 0.104 | 0.513 ± 0.076 | 0.065 ± 0.020 | 0.106 ± 0.033 |
| small ResNet, mean pool | 0.463 ± 0.071 | 0.446 ± 0.070 | 0.465 ± 0.084 | 0.089 ± 0.011 | 0.148 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 7.6 | 18.4 | 109.0 | 115.0 |
| small ResNet, mean pool | 11.6 | 14.4 | 119.8 | 104.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.510 ± 0.051 | 0.473 ± 0.109 | 0.595 ± 0.131 | 0.727 ± 0.041 | 0.566 ± 0.087 |
| small ResNet, mean pool | 0.517 ± 0.022 | 0.446 ± 0.052 | 0.675 ± 0.107 | 0.761 ± 0.052 | 0.560 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 81.8 | 91.2 | 31.2 | 45.8 |
| small ResNet, mean pool | 77.2 | 95.8 | 25.0 | 52.0 |
