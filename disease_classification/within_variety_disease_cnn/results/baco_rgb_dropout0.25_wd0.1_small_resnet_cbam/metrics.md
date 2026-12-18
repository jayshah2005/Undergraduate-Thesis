# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.502 ± 0.070 | 0.484 ± 0.174 | 0.516 ± 0.098 | 0.419 ± 0.098 | 0.446 ± 0.135 |
| small ResNet + CBAM, mean pool | 0.522 ± 0.069 | 0.267 ± 0.062 | 0.715 ± 0.136 | 0.435 ± 0.100 | 0.324 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 51.8 | 55.2 | 68.2 | 72.8 |
| small ResNet + CBAM, mean pool | 28.6 | 78.4 | 40.2 | 100.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.523 ± 0.022 | 0.501 ± 0.109 | 0.549 ± 0.102 | 0.570 ± 0.019 | 0.528 ± 0.061 |
| small ResNet + CBAM, mean pool | 0.509 ± 0.021 | 0.390 ± 0.095 | 0.651 ± 0.113 | 0.575 ± 0.036 | 0.459 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 67.6 | 67.4 | 51.0 | 62.0 |
| small ResNet + CBAM, mean pool | 52.6 | 82.4 | 39.4 | 73.6 |
