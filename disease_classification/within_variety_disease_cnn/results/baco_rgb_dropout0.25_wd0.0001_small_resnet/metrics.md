# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.498 ± 0.064 | 0.546 ± 0.143 | 0.462 ± 0.186 | 0.442 ± 0.057 | 0.480 ± 0.054 |
| small ResNet, mean pool | 0.509 ± 0.062 | 0.593 ± 0.183 | 0.445 ± 0.098 | 0.442 ± 0.072 | 0.502 ± 0.108 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58.4 | 48.6 | 75.8 | 65.2 |
| small ResNet, mean pool | 63.4 | 43.6 | 78.2 | 62.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.523 ± 0.024 | 0.412 ± 0.101 | 0.657 ± 0.081 | 0.589 ± 0.023 | 0.479 ± 0.070 |
| small ResNet, mean pool | 0.521 ± 0.008 | 0.470 ± 0.104 | 0.582 ± 0.113 | 0.576 ± 0.014 | 0.511 ± 0.056 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 55.6 | 79.4 | 38.8 | 74.2 |
| small ResNet, mean pool | 63.4 | 71.6 | 47.2 | 65.8 |
