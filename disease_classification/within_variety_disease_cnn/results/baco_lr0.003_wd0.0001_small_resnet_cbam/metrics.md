# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.543 ± 0.057 | 0.578 ± 0.080 | 0.516 ± 0.082 | 0.476 ± 0.050 | 0.521 ± 0.058 |
| small ResNet + CBAM, mean pool | 0.530 ± 0.073 | 0.583 ± 0.115 | 0.489 ± 0.190 | 0.475 ± 0.059 | 0.516 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 61.8 | 45.2 | 68.2 | 72.8 |
| small ResNet + CBAM, mean pool | 62.4 | 44.6 | 72.0 | 69.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.509 ± 0.031 | 0.422 ± 0.154 | 0.612 ± 0.201 | 0.584 ± 0.065 | 0.470 ± 0.101 |
| small ResNet + CBAM, mean pool | 0.500 ± 0.019 | 0.446 ± 0.101 | 0.565 ± 0.125 | 0.554 ± 0.031 | 0.487 ± 0.061 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 57.0 | 78.0 | 43.8 | 69.2 |
| small ResNet + CBAM, mean pool | 60.2 | 74.8 | 49.2 | 63.8 |
