# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.527 ± 0.067 | 0.600 ± 0.120 | 0.472 ± 0.126 | 0.466 ± 0.063 | 0.521 ± 0.068 |
| small ResNet, mean pool | 0.511 ± 0.050 | 0.488 ± 0.086 | 0.529 ± 0.143 | 0.446 ± 0.040 | 0.461 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 64.2 | 42.8 | 74.4 | 66.6 |
| small ResNet, mean pool | 52.2 | 54.8 | 66.4 | 74.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.502 ± 0.037 | 0.338 ± 0.052 | 0.699 ± 0.088 | 0.579 ± 0.064 | 0.424 ± 0.045 |
| small ResNet, mean pool | 0.485 ± 0.022 | 0.483 ± 0.116 | 0.488 ± 0.135 | 0.532 ± 0.029 | 0.500 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 45.6 | 89.4 | 34.0 | 79.0 |
| small ResNet, mean pool | 65.2 | 69.8 | 57.8 | 55.2 |
