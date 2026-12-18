# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.550 ± 0.012 | 0.567 ± 0.085 | 0.533 ± 0.078 | 0.537 ± 0.012 | 0.549 ± 0.041 |
| small ResNet, mean pool | 0.511 ± 0.043 | 0.513 ± 0.092 | 0.509 ± 0.095 | 0.500 ± 0.047 | 0.504 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 69.2 | 52.8 | 59.8 | 68.2 |
| small ResNet, mean pool | 62.6 | 59.4 | 62.8 | 65.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.602 ± 0.049 | 0.543 ± 0.081 | 0.635 ± 0.107 | 0.455 ± 0.059 | 0.490 ± 0.031 |
| small ResNet, mean pool | 0.577 ± 0.084 | 0.482 ± 0.050 | 0.628 ± 0.145 | 0.428 ± 0.079 | 0.448 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 47.8 | 40.2 | 59.2 | 102.8 |
| small ResNet, mean pool | 42.4 | 45.6 | 60.2 | 101.8 |
