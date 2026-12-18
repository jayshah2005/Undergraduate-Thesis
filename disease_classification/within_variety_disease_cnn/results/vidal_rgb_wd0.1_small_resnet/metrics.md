# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.460 ± 0.096 | 0.423 ± 0.082 | 0.464 ± 0.115 | 0.085 ± 0.010 | 0.140 ± 0.015 |
| small ResNet, mean pool | 0.503 ± 0.064 | 0.408 ± 0.169 | 0.514 ± 0.088 | 0.086 ± 0.023 | 0.142 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 11.0 | 15.0 | 120.0 | 104.0 |
| small ResNet, mean pool | 10.6 | 15.4 | 108.8 | 115.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.483 ± 0.038 | 0.447 ± 0.100 | 0.564 ± 0.110 | 0.698 ± 0.016 | 0.540 ± 0.070 |
| small ResNet, mean pool | 0.483 ± 0.041 | 0.435 ± 0.098 | 0.592 ± 0.094 | 0.706 ± 0.013 | 0.533 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 77.4 | 95.6 | 33.6 | 43.4 |
| small ResNet, mean pool | 75.2 | 97.8 | 31.4 | 45.6 |
