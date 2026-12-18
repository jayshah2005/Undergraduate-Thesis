# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.540 ± 0.061 | 0.639 ± 0.143 | 0.464 ± 0.186 | 0.481 ± 0.038 | 0.541 ± 0.057 |
| small ResNet, mean pool | 0.514 ± 0.069 | 0.447 ± 0.113 | 0.565 ± 0.179 | 0.447 ± 0.064 | 0.438 ± 0.066 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 68.4 | 38.6 | 75.6 | 65.4 |
| small ResNet, mean pool | 47.8 | 59.2 | 61.4 | 79.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.529 ± 0.034 | 0.441 ± 0.101 | 0.634 ± 0.093 | 0.591 ± 0.045 | 0.500 ± 0.070 |
| small ResNet, mean pool | 0.527 ± 0.014 | 0.450 ± 0.122 | 0.619 ± 0.120 | 0.588 ± 0.014 | 0.503 ± 0.067 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 59.6 | 75.4 | 41.4 | 71.6 |
| small ResNet, mean pool | 60.8 | 74.2 | 43.0 | 70.0 |
