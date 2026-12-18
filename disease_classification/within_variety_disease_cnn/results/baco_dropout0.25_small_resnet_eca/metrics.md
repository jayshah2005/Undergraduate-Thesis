# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.573 ± 0.014 | 0.572 ± 0.101 | 0.573 ± 0.060 | 0.503 ± 0.012 | 0.533 ± 0.048 |
| small ResNet + ECA, mean pool | 0.539 ± 0.059 | 0.557 ± 0.130 | 0.525 ± 0.157 | 0.476 ± 0.048 | 0.506 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 61.2 | 45.8 | 60.2 | 80.8 |
| small ResNet + ECA, mean pool | 59.6 | 47.4 | 67.0 | 74.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.506 ± 0.026 | 0.369 ± 0.138 | 0.671 ± 0.150 | 0.576 ± 0.048 | 0.437 ± 0.099 |
| small ResNet + ECA, mean pool | 0.512 ± 0.039 | 0.455 ± 0.217 | 0.581 ± 0.184 | 0.557 ± 0.043 | 0.480 ± 0.152 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 49.8 | 85.2 | 37.2 | 75.8 |
| small ResNet + ECA, mean pool | 61.4 | 73.6 | 47.4 | 65.6 |
