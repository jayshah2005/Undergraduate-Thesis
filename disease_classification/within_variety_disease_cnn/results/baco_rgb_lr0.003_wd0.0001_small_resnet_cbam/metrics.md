# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.486 ± 0.052 | 0.428 ± 0.143 | 0.530 ± 0.153 | 0.409 ± 0.057 | 0.411 ± 0.080 |
| small ResNet + CBAM, mean pool | 0.501 ± 0.055 | 0.363 ± 0.176 | 0.606 ± 0.178 | 0.414 ± 0.074 | 0.373 ± 0.094 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 45.8 | 61.2 | 66.2 | 74.8 |
| small ResNet + CBAM, mean pool | 38.8 | 68.2 | 55.6 | 85.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.505 ± 0.010 | 0.431 ± 0.096 | 0.593 ± 0.102 | 0.560 ± 0.014 | 0.482 ± 0.057 |
| small ResNet + CBAM, mean pool | 0.508 ± 0.018 | 0.449 ± 0.086 | 0.579 ± 0.098 | 0.562 ± 0.025 | 0.495 ± 0.050 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 58.2 | 76.8 | 46.0 | 67.0 |
| small ResNet + CBAM, mean pool | 60.6 | 74.4 | 47.6 | 65.4 |
