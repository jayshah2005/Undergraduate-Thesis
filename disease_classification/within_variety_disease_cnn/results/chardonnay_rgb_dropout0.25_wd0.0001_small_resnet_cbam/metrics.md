# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.573 ± 0.024 | 0.400 ± 0.068 | 0.738 ± 0.054 | 0.593 ± 0.032 | 0.475 ± 0.057 |
| small ResNet + CBAM, mean pool | 0.553 ± 0.030 | 0.461 ± 0.101 | 0.641 ± 0.067 | 0.548 ± 0.031 | 0.497 ± 0.071 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 48.8 | 73.2 | 33.6 | 94.4 |
| small ResNet + CBAM, mean pool | 56.2 | 65.8 | 46.0 | 82.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.597 ± 0.011 | 0.459 ± 0.103 | 0.672 ± 0.058 | 0.430 ± 0.021 | 0.441 ± 0.056 |
| small ResNet + CBAM, mean pool | 0.617 ± 0.015 | 0.443 ± 0.119 | 0.711 ± 0.044 | 0.449 ± 0.033 | 0.443 ± 0.078 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 40.4 | 47.6 | 53.2 | 108.8 |
| small ResNet + CBAM, mean pool | 39.0 | 49.0 | 46.8 | 115.2 |
