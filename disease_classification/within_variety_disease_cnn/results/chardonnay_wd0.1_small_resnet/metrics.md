# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.546 ± 0.026 | 0.557 ± 0.092 | 0.536 ± 0.134 | 0.539 ± 0.035 | 0.543 ± 0.030 |
| small ResNet, mean pool | 0.550 ± 0.022 | 0.570 ± 0.030 | 0.530 ± 0.062 | 0.538 ± 0.024 | 0.553 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 68.0 | 54.0 | 59.4 | 68.6 |
| small ResNet, mean pool | 69.6 | 52.4 | 60.2 | 67.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.567 ± 0.039 | 0.486 ± 0.091 | 0.611 ± 0.099 | 0.409 ± 0.038 | 0.439 ± 0.035 |
| small ResNet, mean pool | 0.575 ± 0.045 | 0.475 ± 0.073 | 0.630 ± 0.096 | 0.416 ± 0.047 | 0.440 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 42.8 | 45.2 | 63.0 | 99.0 |
| small ResNet, mean pool | 41.8 | 46.2 | 60.0 | 102.0 |
