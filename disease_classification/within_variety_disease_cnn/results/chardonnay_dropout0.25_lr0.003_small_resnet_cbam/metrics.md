# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.545 ± 0.028 | 0.574 ± 0.047 | 0.517 ± 0.085 | 0.534 ± 0.030 | 0.551 ± 0.019 |
| small ResNet + CBAM, mean pool | 0.529 ± 0.033 | 0.559 ± 0.085 | 0.500 ± 0.058 | 0.515 ± 0.032 | 0.534 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 70.0 | 52.0 | 61.8 | 66.2 |
| small ResNet + CBAM, mean pool | 68.2 | 53.8 | 64.0 | 64.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.564 ± 0.038 | 0.480 ± 0.050 | 0.610 ± 0.072 | 0.404 ± 0.040 | 0.436 ± 0.028 |
| small ResNet + CBAM, mean pool | 0.606 ± 0.036 | 0.418 ± 0.041 | 0.707 ± 0.062 | 0.442 ± 0.054 | 0.428 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 42.2 | 45.8 | 63.2 | 98.8 |
| small ResNet + CBAM, mean pool | 36.8 | 51.2 | 47.4 | 114.6 |
