# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.530 ± 0.025 | 0.492 ± 0.172 | 0.567 ± 0.148 | 0.518 ± 0.037 | 0.492 ± 0.105 |
| small ResNet + ECA, mean pool | 0.554 ± 0.021 | 0.561 ± 0.047 | 0.548 ± 0.075 | 0.544 ± 0.026 | 0.551 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 60.0 | 62.0 | 55.4 | 72.6 |
| small ResNet + ECA, mean pool | 68.4 | 53.6 | 57.8 | 70.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.579 ± 0.079 | 0.473 ± 0.067 | 0.637 ± 0.146 | 0.434 ± 0.095 | 0.443 ± 0.037 |
| small ResNet + ECA, mean pool | 0.539 ± 0.080 | 0.505 ± 0.131 | 0.558 ± 0.181 | 0.396 ± 0.057 | 0.431 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 41.6 | 46.4 | 58.8 | 103.2 |
| small ResNet + ECA, mean pool | 44.4 | 43.6 | 71.6 | 90.4 |
