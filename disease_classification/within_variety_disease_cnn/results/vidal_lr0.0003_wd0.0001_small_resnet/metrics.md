# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.375 ± 0.069 | 0.523 ± 0.114 | 0.358 ± 0.084 | 0.086 ± 0.015 | 0.148 ± 0.026 |
| small ResNet, mean pool | 0.467 ± 0.086 | 0.477 ± 0.150 | 0.466 ± 0.105 | 0.093 ± 0.024 | 0.155 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 13.6 | 12.4 | 143.8 | 80.2 |
| small ResNet, mean pool | 12.4 | 13.6 | 119.6 | 104.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.480 ± 0.048 | 0.429 ± 0.117 | 0.595 ± 0.154 | 0.708 ± 0.045 | 0.525 ± 0.092 |
| small ResNet, mean pool | 0.496 ± 0.045 | 0.491 ± 0.083 | 0.506 ± 0.068 | 0.690 ± 0.027 | 0.571 ± 0.062 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 74.2 | 98.8 | 31.2 | 45.8 |
| small ResNet, mean pool | 85.0 | 88.0 | 38.0 | 39.0 |
