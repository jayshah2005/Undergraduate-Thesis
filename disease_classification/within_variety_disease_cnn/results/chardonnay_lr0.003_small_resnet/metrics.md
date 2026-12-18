# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.532 ± 0.029 | 0.566 ± 0.044 | 0.500 ± 0.082 | 0.521 ± 0.029 | 0.541 ± 0.021 |
| small ResNet, mean pool | 0.539 ± 0.015 | 0.585 ± 0.063 | 0.495 ± 0.065 | 0.525 ± 0.015 | 0.552 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 69.0 | 53.0 | 64.0 | 64.0 |
| small ResNet, mean pool | 71.4 | 50.6 | 64.6 | 63.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.622 ± 0.043 | 0.489 ± 0.051 | 0.694 ± 0.085 | 0.472 ± 0.057 | 0.476 ± 0.024 |
| small ResNet, mean pool | 0.626 ± 0.020 | 0.430 ± 0.072 | 0.732 ± 0.044 | 0.466 ± 0.030 | 0.445 ± 0.047 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 43.0 | 45.0 | 49.6 | 112.4 |
| small ResNet, mean pool | 37.8 | 50.2 | 43.4 | 118.6 |
