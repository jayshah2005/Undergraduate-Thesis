# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.538 ± 0.013 | 0.577 ± 0.070 | 0.500 ± 0.078 | 0.525 ± 0.014 | 0.548 ± 0.029 |
| small ResNet, mean pool | 0.533 ± 0.026 | 0.589 ± 0.038 | 0.480 ± 0.084 | 0.521 ± 0.024 | 0.551 ± 0.007 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 70.4 | 51.6 | 64.0 | 64.0 |
| small ResNet, mean pool | 71.8 | 50.2 | 66.6 | 61.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.606 ± 0.089 | 0.480 ± 0.089 | 0.674 ± 0.179 | 0.473 ± 0.098 | 0.462 ± 0.034 |
| small ResNet, mean pool | 0.602 ± 0.058 | 0.466 ± 0.074 | 0.675 ± 0.125 | 0.452 ± 0.065 | 0.451 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 42.2 | 45.8 | 52.8 | 109.2 |
| small ResNet, mean pool | 41.0 | 47.0 | 52.6 | 109.4 |
