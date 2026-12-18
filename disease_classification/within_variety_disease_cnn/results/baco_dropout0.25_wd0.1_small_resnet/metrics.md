# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.573 ± 0.012 | 0.581 ± 0.138 | 0.566 ± 0.087 | 0.502 ± 0.011 | 0.533 ± 0.070 |
| small ResNet, mean pool | 0.509 ± 0.058 | 0.497 ± 0.057 | 0.518 ± 0.142 | 0.447 ± 0.047 | 0.466 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 62.2 | 44.8 | 61.2 | 79.8 |
| small ResNet, mean pool | 53.2 | 53.8 | 68.0 | 73.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.512 ± 0.026 | 0.418 ± 0.138 | 0.625 ± 0.118 | 0.570 ± 0.026 | 0.472 ± 0.099 |
| small ResNet, mean pool | 0.514 ± 0.022 | 0.539 ± 0.105 | 0.483 ± 0.098 | 0.555 ± 0.017 | 0.543 ± 0.060 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 56.4 | 78.6 | 42.4 | 70.6 |
| small ResNet, mean pool | 72.8 | 62.2 | 58.4 | 54.6 |
