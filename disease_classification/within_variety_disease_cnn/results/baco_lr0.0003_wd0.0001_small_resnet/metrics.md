# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.572 ± 0.037 | 0.409 ± 0.124 | 0.695 ± 0.090 | 0.504 ± 0.051 | 0.445 ± 0.088 |
| small ResNet, mean pool | 0.494 ± 0.058 | 0.520 ± 0.164 | 0.475 ± 0.100 | 0.423 ± 0.066 | 0.462 ± 0.101 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 43.8 | 63.2 | 43.0 | 98.0 |
| small ResNet, mean pool | 55.6 | 51.4 | 74.0 | 67.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.507 ± 0.015 | 0.440 ± 0.079 | 0.588 ± 0.115 | 0.565 ± 0.031 | 0.490 ± 0.042 |
| small ResNet, mean pool | 0.511 ± 0.023 | 0.487 ± 0.100 | 0.540 ± 0.096 | 0.558 ± 0.022 | 0.516 ± 0.059 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 59.4 | 75.6 | 46.6 | 66.4 |
| small ResNet, mean pool | 65.8 | 69.2 | 52.0 | 61.0 |
