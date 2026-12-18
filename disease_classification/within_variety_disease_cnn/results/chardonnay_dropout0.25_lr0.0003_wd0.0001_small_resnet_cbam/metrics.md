# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.513 ± 0.029 | 0.577 ± 0.102 | 0.452 ± 0.085 | 0.500 ± 0.024 | 0.533 ± 0.054 |
| small ResNet + CBAM, mean pool | 0.542 ± 0.017 | 0.556 ± 0.093 | 0.528 ± 0.110 | 0.532 ± 0.021 | 0.539 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 70.4 | 51.6 | 70.2 | 57.8 |
| small ResNet + CBAM, mean pool | 67.8 | 54.2 | 60.4 | 67.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.601 ± 0.096 | 0.391 ± 0.098 | 0.715 ± 0.194 | 0.461 ± 0.089 | 0.407 ± 0.040 |
| small ResNet + CBAM, mean pool | 0.543 ± 0.058 | 0.530 ± 0.041 | 0.551 ± 0.089 | 0.394 ± 0.046 | 0.451 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 34.4 | 53.6 | 46.2 | 115.8 |
| small ResNet + CBAM, mean pool | 46.6 | 41.4 | 72.8 | 89.2 |
