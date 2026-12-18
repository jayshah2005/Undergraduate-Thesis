# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.550 ± 0.058 | 0.520 ± 0.080 | 0.573 ± 0.117 | 0.484 ± 0.051 | 0.498 ± 0.052 |
| small ResNet, mean pool | 0.499 ± 0.067 | 0.366 ± 0.140 | 0.600 ± 0.088 | 0.399 ± 0.109 | 0.379 ± 0.126 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 55.6 | 51.4 | 60.2 | 80.8 |
| small ResNet, mean pool | 39.2 | 67.8 | 56.4 | 84.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.495 ± 0.016 | 0.378 ± 0.138 | 0.635 ± 0.160 | 0.560 ± 0.037 | 0.438 ± 0.091 |
| small ResNet, mean pool | 0.509 ± 0.032 | 0.487 ± 0.118 | 0.535 ± 0.102 | 0.554 ± 0.028 | 0.514 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 51.0 | 84.0 | 41.2 | 71.8 |
| small ResNet, mean pool | 65.8 | 69.2 | 52.6 | 60.4 |
