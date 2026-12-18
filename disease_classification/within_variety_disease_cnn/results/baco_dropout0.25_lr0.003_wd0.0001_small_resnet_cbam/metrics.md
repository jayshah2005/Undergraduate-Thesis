# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.564 ± 0.016 | 0.548 ± 0.084 | 0.576 ± 0.068 | 0.495 ± 0.016 | 0.518 ± 0.039 |
| small ResNet + CBAM, mean pool | 0.570 ± 0.021 | 0.581 ± 0.089 | 0.562 ± 0.044 | 0.500 ± 0.021 | 0.536 ± 0.049 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 58.6 | 48.4 | 59.8 | 81.2 |
| small ResNet + CBAM, mean pool | 62.2 | 44.8 | 61.8 | 79.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.510 ± 0.013 | 0.424 ± 0.098 | 0.614 ± 0.110 | 0.571 ± 0.024 | 0.480 ± 0.060 |
| small ResNet + CBAM, mean pool | 0.505 ± 0.023 | 0.465 ± 0.136 | 0.552 ± 0.157 | 0.558 ± 0.028 | 0.497 ± 0.084 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 57.2 | 77.8 | 43.6 | 69.4 |
| small ResNet + CBAM, mean pool | 62.8 | 72.2 | 50.6 | 62.4 |
