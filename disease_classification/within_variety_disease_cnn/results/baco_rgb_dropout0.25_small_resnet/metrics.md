# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.497 ± 0.067 | 0.535 ± 0.158 | 0.468 ± 0.188 | 0.438 ± 0.062 | 0.473 ± 0.068 |
| small ResNet, mean pool | 0.502 ± 0.064 | 0.583 ± 0.167 | 0.441 ± 0.099 | 0.437 ± 0.073 | 0.496 ± 0.102 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 57.2 | 49.8 | 75.0 | 66.0 |
| small ResNet, mean pool | 62.4 | 44.6 | 78.8 | 62.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.522 ± 0.012 | 0.421 ± 0.135 | 0.642 ± 0.142 | 0.589 ± 0.020 | 0.479 ± 0.085 |
| small ResNet, mean pool | 0.521 ± 0.009 | 0.446 ± 0.097 | 0.611 ± 0.107 | 0.580 ± 0.014 | 0.499 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 56.8 | 78.2 | 40.4 | 72.6 |
| small ResNet, mean pool | 60.2 | 74.8 | 44.0 | 69.0 |
