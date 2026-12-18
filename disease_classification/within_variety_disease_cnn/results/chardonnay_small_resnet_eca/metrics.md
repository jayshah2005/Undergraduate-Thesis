# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.542 ± 0.044 | 0.510 ± 0.101 | 0.573 ± 0.100 | 0.533 ± 0.054 | 0.518 ± 0.068 |
| small ResNet + ECA, mean pool | 0.542 ± 0.023 | 0.551 ± 0.085 | 0.534 ± 0.118 | 0.534 ± 0.030 | 0.538 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 62.2 | 59.8 | 54.6 | 73.4 |
| small ResNet + ECA, mean pool | 67.2 | 54.8 | 59.6 | 68.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.587 ± 0.052 | 0.405 ± 0.179 | 0.686 ± 0.171 | 0.434 ± 0.064 | 0.389 ± 0.099 |
| small ResNet + ECA, mean pool | 0.561 ± 0.049 | 0.500 ± 0.117 | 0.594 ± 0.121 | 0.404 ± 0.045 | 0.441 ± 0.059 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 35.6 | 52.4 | 50.8 | 111.2 |
| small ResNet + ECA, mean pool | 44.0 | 44.0 | 65.8 | 96.2 |
