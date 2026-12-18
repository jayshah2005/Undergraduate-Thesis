# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.534 ± 0.027 | 0.338 ± 0.107 | 0.722 ± 0.099 | 0.538 ± 0.054 | 0.408 ± 0.076 |
| small ResNet + CBAM, mean pool | 0.541 ± 0.048 | 0.448 ± 0.075 | 0.630 ± 0.091 | 0.537 ± 0.059 | 0.486 ± 0.062 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 41.2 | 80.8 | 35.6 | 92.4 |
| small ResNet + CBAM, mean pool | 54.6 | 67.4 | 47.4 | 80.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.619 ± 0.028 | 0.450 ± 0.036 | 0.711 ± 0.030 | 0.459 ± 0.040 | 0.454 ± 0.036 |
| small ResNet + CBAM, mean pool | 0.630 ± 0.018 | 0.434 ± 0.063 | 0.737 ± 0.059 | 0.477 ± 0.030 | 0.451 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 39.6 | 48.4 | 46.8 | 115.2 |
| small ResNet + CBAM, mean pool | 38.2 | 49.8 | 42.6 | 119.4 |
