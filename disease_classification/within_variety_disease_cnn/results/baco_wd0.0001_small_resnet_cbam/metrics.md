# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.559 ± 0.058 | 0.628 ± 0.085 | 0.506 ± 0.090 | 0.492 ± 0.048 | 0.550 ± 0.057 |
| small ResNet + CBAM, mean pool | 0.548 ± 0.048 | 0.490 ± 0.035 | 0.593 ± 0.102 | 0.482 ± 0.044 | 0.484 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 67.2 | 39.8 | 69.6 | 71.4 |
| small ResNet + CBAM, mean pool | 52.4 | 54.6 | 57.4 | 83.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.491 ± 0.020 | 0.379 ± 0.063 | 0.625 ± 0.056 | 0.546 ± 0.024 | 0.446 ± 0.049 |
| small ResNet + CBAM, mean pool | 0.486 ± 0.018 | 0.311 ± 0.130 | 0.696 ± 0.140 | 0.550 ± 0.037 | 0.385 ± 0.104 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 51.2 | 83.8 | 42.4 | 70.6 |
| small ResNet + CBAM, mean pool | 42.0 | 93.0 | 34.4 | 78.6 |
