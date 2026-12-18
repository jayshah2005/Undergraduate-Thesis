# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.556 ± 0.029 | 0.593 ± 0.039 | 0.520 ± 0.088 | 0.544 ± 0.030 | 0.566 ± 0.012 |
| small ResNet + CBAM, mean pool | 0.538 ± 0.025 | 0.602 ± 0.054 | 0.477 ± 0.089 | 0.525 ± 0.024 | 0.559 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 72.4 | 49.6 | 61.4 | 66.6 |
| small ResNet + CBAM, mean pool | 73.4 | 48.6 | 67.0 | 61.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.573 ± 0.023 | 0.514 ± 0.015 | 0.605 ± 0.039 | 0.415 ± 0.023 | 0.459 ± 0.014 |
| small ResNet + CBAM, mean pool | 0.594 ± 0.055 | 0.457 ± 0.089 | 0.669 ± 0.110 | 0.439 ± 0.064 | 0.441 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 45.2 | 42.8 | 64.0 | 98.0 |
| small ResNet + CBAM, mean pool | 40.2 | 47.8 | 53.6 | 108.4 |
