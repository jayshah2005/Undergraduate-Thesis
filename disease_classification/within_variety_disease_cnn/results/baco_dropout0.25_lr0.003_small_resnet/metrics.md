# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.518 ± 0.051 | 0.540 ± 0.075 | 0.501 ± 0.125 | 0.455 ± 0.039 | 0.491 ± 0.035 |
| small ResNet, mean pool | 0.525 ± 0.046 | 0.538 ± 0.101 | 0.515 ± 0.116 | 0.460 ± 0.041 | 0.492 ± 0.049 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 57.8 | 49.2 | 70.4 | 70.6 |
| small ResNet, mean pool | 57.6 | 49.4 | 68.4 | 72.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.499 ± 0.022 | 0.379 ± 0.153 | 0.642 ± 0.144 | 0.558 ± 0.027 | 0.437 ± 0.116 |
| small ResNet, mean pool | 0.506 ± 0.029 | 0.441 ± 0.144 | 0.582 ± 0.216 | 0.576 ± 0.059 | 0.482 ± 0.080 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 51.2 | 83.8 | 40.4 | 72.6 |
| small ResNet, mean pool | 59.6 | 75.4 | 47.2 | 65.8 |
