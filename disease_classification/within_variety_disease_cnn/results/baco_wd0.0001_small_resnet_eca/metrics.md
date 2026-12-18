# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.541 ± 0.054 | 0.479 ± 0.175 | 0.589 ± 0.156 | 0.467 ± 0.051 | 0.461 ± 0.110 |
| small ResNet + ECA, mean pool | 0.519 ± 0.064 | 0.598 ± 0.140 | 0.460 ± 0.133 | 0.458 ± 0.052 | 0.513 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 51.2 | 55.8 | 58.0 | 83.0 |
| small ResNet + ECA, mean pool | 64.0 | 43.0 | 76.2 | 64.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.494 ± 0.037 | 0.387 ± 0.194 | 0.623 ± 0.160 | 0.545 ± 0.025 | 0.433 ± 0.137 |
| small ResNet + ECA, mean pool | 0.498 ± 0.045 | 0.404 ± 0.175 | 0.609 ± 0.153 | 0.540 ± 0.075 | 0.449 ± 0.143 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 52.2 | 82.8 | 42.6 | 70.4 |
| small ResNet + ECA, mean pool | 54.6 | 80.4 | 44.2 | 68.8 |
