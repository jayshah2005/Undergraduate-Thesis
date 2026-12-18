# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.552 ± 0.028 | 0.561 ± 0.069 | 0.544 ± 0.089 | 0.542 ± 0.035 | 0.548 ± 0.034 |
| small ResNet + ECA, mean pool | 0.556 ± 0.006 | 0.549 ± 0.066 | 0.562 ± 0.061 | 0.545 ± 0.008 | 0.545 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 68.4 | 53.6 | 58.4 | 69.6 |
| small ResNet + ECA, mean pool | 67.0 | 55.0 | 56.0 | 72.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.552 ± 0.069 | 0.461 ± 0.058 | 0.601 ± 0.109 | 0.392 ± 0.063 | 0.422 ± 0.051 |
| small ResNet + ECA, mean pool | 0.622 ± 0.050 | 0.427 ± 0.055 | 0.727 ± 0.102 | 0.473 ± 0.075 | 0.443 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 40.6 | 47.4 | 64.6 | 97.4 |
| small ResNet + ECA, mean pool | 37.6 | 50.4 | 44.2 | 117.8 |
