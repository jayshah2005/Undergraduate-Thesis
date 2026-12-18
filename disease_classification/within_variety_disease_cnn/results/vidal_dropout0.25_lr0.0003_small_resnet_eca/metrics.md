# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.431 ± 0.173 | 0.531 ± 0.162 | 0.420 ± 0.211 | 0.098 ± 0.010 | 0.162 ± 0.009 |
| small ResNet + ECA, mean pool | 0.414 ± 0.110 | 0.523 ± 0.129 | 0.401 ± 0.136 | 0.092 ± 0.009 | 0.155 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 13.8 | 12.2 | 130.0 | 94.0 |
| small ResNet + ECA, mean pool | 13.6 | 12.4 | 134.2 | 89.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.453 ± 0.070 | 0.366 ± 0.130 | 0.647 ± 0.087 | 0.694 ± 0.041 | 0.472 ± 0.112 |
| small ResNet + ECA, mean pool | 0.518 ± 0.049 | 0.514 ± 0.060 | 0.525 ± 0.099 | 0.709 ± 0.044 | 0.595 ± 0.050 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 63.4 | 109.6 | 27.2 | 49.8 |
| small ResNet + ECA, mean pool | 89.0 | 84.0 | 36.6 | 40.4 |
