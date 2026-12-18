# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.474 ± 0.113 | 0.415 ± 0.110 | 0.481 ± 0.136 | 0.086 ± 0.014 | 0.141 ± 0.022 |
| small ResNet, mean pool | 0.496 ± 0.062 | 0.385 ± 0.144 | 0.509 ± 0.078 | 0.082 ± 0.026 | 0.135 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 10.8 | 15.2 | 116.2 | 107.8 |
| small ResNet, mean pool | 10.0 | 16.0 | 110.0 | 114.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.493 ± 0.040 | 0.469 ± 0.085 | 0.545 ± 0.067 | 0.698 ± 0.012 | 0.558 ± 0.061 |
| small ResNet, mean pool | 0.481 ± 0.010 | 0.439 ± 0.040 | 0.574 ± 0.063 | 0.700 ± 0.014 | 0.539 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 81.2 | 91.8 | 35.0 | 42.0 |
| small ResNet, mean pool | 76.0 | 97.0 | 32.8 | 44.2 |
