# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.380 ± 0.107 | 0.523 ± 0.089 | 0.363 ± 0.129 | 0.088 ± 0.004 | 0.149 ± 0.003 |
| small ResNet + CBAM, mean pool | 0.400 ± 0.070 | 0.500 ± 0.061 | 0.388 ± 0.084 | 0.087 ± 0.004 | 0.148 ± 0.006 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 13.6 | 12.4 | 142.6 | 81.4 |
| small ResNet + CBAM, mean pool | 13.0 | 13.0 | 137.0 | 87.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.505 ± 0.028 | 0.480 ± 0.059 | 0.561 ± 0.046 | 0.710 ± 0.009 | 0.571 ± 0.042 |
| small ResNet + CBAM, mean pool | 0.493 ± 0.021 | 0.464 ± 0.021 | 0.558 ± 0.068 | 0.703 ± 0.031 | 0.558 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 83.0 | 90.0 | 33.8 | 43.2 |
| small ResNet + CBAM, mean pool | 80.2 | 92.8 | 34.0 | 43.0 |
