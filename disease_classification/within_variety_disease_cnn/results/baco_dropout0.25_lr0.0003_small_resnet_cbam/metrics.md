# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.538 ± 0.074 | 0.566 ± 0.116 | 0.516 ± 0.122 | 0.472 ± 0.060 | 0.512 ± 0.076 |
| small ResNet + CBAM, mean pool | 0.527 ± 0.045 | 0.594 ± 0.099 | 0.477 ± 0.101 | 0.464 ± 0.034 | 0.518 ± 0.050 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 60.6 | 46.4 | 68.2 | 72.8 |
| small ResNet + CBAM, mean pool | 63.6 | 43.4 | 73.8 | 67.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.490 ± 0.040 | 0.397 ± 0.204 | 0.602 ± 0.158 | 0.520 ± 0.069 | 0.432 ± 0.176 |
| small ResNet + CBAM, mean pool | 0.485 ± 0.031 | 0.304 ± 0.087 | 0.701 ± 0.075 | 0.544 ± 0.047 | 0.385 ± 0.086 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 53.6 | 81.4 | 45.0 | 68.0 |
| small ResNet + CBAM, mean pool | 41.0 | 94.0 | 33.8 | 79.2 |
