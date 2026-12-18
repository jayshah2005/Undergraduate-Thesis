# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.522 ± 0.069 | 0.673 ± 0.111 | 0.407 ± 0.177 | 0.470 ± 0.050 | 0.547 ± 0.041 |
| small ResNet + CBAM, mean pool | 0.534 ± 0.049 | 0.604 ± 0.144 | 0.481 ± 0.175 | 0.475 ± 0.035 | 0.523 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 72.0 | 35.0 | 83.6 | 57.4 |
| small ResNet + CBAM, mean pool | 64.6 | 42.4 | 73.2 | 67.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.490 ± 0.017 | 0.413 ± 0.126 | 0.581 ± 0.127 | 0.541 ± 0.017 | 0.460 ± 0.080 |
| small ResNet + CBAM, mean pool | 0.493 ± 0.024 | 0.347 ± 0.115 | 0.667 ± 0.095 | 0.550 ± 0.025 | 0.417 ± 0.103 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 55.8 | 79.2 | 47.4 | 65.6 |
| small ResNet + CBAM, mean pool | 46.8 | 88.2 | 37.6 | 75.4 |
