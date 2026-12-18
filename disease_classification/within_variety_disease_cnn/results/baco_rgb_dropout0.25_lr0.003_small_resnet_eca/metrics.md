# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.583 ± 0.030 | 0.458 ± 0.085 | 0.678 ± 0.090 | 0.525 ± 0.044 | 0.483 ± 0.051 |
| small ResNet + ECA, mean pool | 0.539 ± 0.053 | 0.594 ± 0.091 | 0.496 ± 0.118 | 0.476 ± 0.044 | 0.525 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 49.0 | 58.0 | 45.4 | 95.6 |
| small ResNet + ECA, mean pool | 63.6 | 43.4 | 71.0 | 70.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.527 ± 0.017 | 0.550 ± 0.071 | 0.499 ± 0.064 | 0.567 ± 0.014 | 0.557 ± 0.038 |
| small ResNet + ECA, mean pool | 0.524 ± 0.018 | 0.459 ± 0.059 | 0.602 ± 0.055 | 0.579 ± 0.019 | 0.511 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 74.2 | 60.8 | 56.6 | 56.4 |
| small ResNet + ECA, mean pool | 62.0 | 73.0 | 45.0 | 68.0 |
