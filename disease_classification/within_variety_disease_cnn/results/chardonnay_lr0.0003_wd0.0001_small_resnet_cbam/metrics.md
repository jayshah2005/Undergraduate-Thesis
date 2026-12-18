# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.551 ± 0.024 | 0.561 ± 0.075 | 0.542 ± 0.118 | 0.544 ± 0.036 | 0.548 ± 0.022 |
| small ResNet + CBAM, mean pool | 0.544 ± 0.019 | 0.503 ± 0.101 | 0.583 ± 0.105 | 0.538 ± 0.026 | 0.514 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 68.4 | 53.6 | 58.6 | 69.4 |
| small ResNet + CBAM, mean pool | 61.4 | 60.6 | 53.4 | 74.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.562 ± 0.049 | 0.430 ± 0.077 | 0.635 ± 0.095 | 0.395 ± 0.057 | 0.408 ± 0.046 |
| small ResNet + CBAM, mean pool | 0.534 ± 0.069 | 0.495 ± 0.073 | 0.554 ± 0.131 | 0.385 ± 0.054 | 0.428 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 37.8 | 50.2 | 59.2 | 102.8 |
| small ResNet + CBAM, mean pool | 43.6 | 44.4 | 72.2 | 89.8 |
