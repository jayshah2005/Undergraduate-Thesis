# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.556 ± 0.026 | 0.451 ± 0.048 | 0.656 ± 0.035 | 0.555 ± 0.033 | 0.497 ± 0.039 |
| small ResNet + ECA, mean pool | 0.531 ± 0.034 | 0.461 ± 0.030 | 0.598 ± 0.055 | 0.524 ± 0.044 | 0.490 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 55.0 | 67.0 | 44.0 | 84.0 |
| small ResNet + ECA, mean pool | 56.2 | 65.8 | 51.4 | 76.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.619 ± 0.018 | 0.402 ± 0.159 | 0.737 ± 0.098 | 0.452 ± 0.032 | 0.415 ± 0.090 |
| small ResNet + ECA, mean pool | 0.612 ± 0.018 | 0.450 ± 0.096 | 0.700 ± 0.050 | 0.447 ± 0.033 | 0.446 ± 0.063 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 35.4 | 52.6 | 42.6 | 119.4 |
| small ResNet + ECA, mean pool | 39.6 | 48.4 | 48.6 | 113.4 |
