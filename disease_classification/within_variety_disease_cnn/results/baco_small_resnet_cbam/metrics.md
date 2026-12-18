# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.548 ± 0.057 | 0.602 ± 0.125 | 0.506 ± 0.121 | 0.482 ± 0.044 | 0.531 ± 0.066 |
| small ResNet + CBAM, mean pool | 0.546 ± 0.046 | 0.503 ± 0.043 | 0.579 ± 0.097 | 0.479 ± 0.041 | 0.489 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 64.4 | 42.6 | 69.6 | 71.4 |
| small ResNet + CBAM, mean pool | 53.8 | 53.2 | 59.4 | 81.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.495 ± 0.016 | 0.413 ± 0.119 | 0.593 ± 0.150 | 0.555 ± 0.029 | 0.462 ± 0.085 |
| small ResNet + CBAM, mean pool | 0.485 ± 0.020 | 0.353 ± 0.115 | 0.644 ± 0.123 | 0.542 ± 0.025 | 0.419 ± 0.084 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 55.8 | 79.2 | 46.0 | 67.0 |
| small ResNet + CBAM, mean pool | 47.6 | 87.4 | 40.2 | 72.8 |
