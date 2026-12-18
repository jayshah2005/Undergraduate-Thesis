# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.542 ± 0.038 | 0.449 ± 0.139 | 0.630 ± 0.102 | 0.533 ± 0.054 | 0.480 ± 0.096 |
| small ResNet, mean pool | 0.550 ± 0.014 | 0.548 ± 0.060 | 0.552 ± 0.051 | 0.538 ± 0.014 | 0.541 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 54.8 | 67.2 | 47.4 | 80.6 |
| small ResNet, mean pool | 66.8 | 55.2 | 57.4 | 70.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.582 ± 0.057 | 0.409 ± 0.074 | 0.675 ± 0.123 | 0.416 ± 0.050 | 0.407 ± 0.028 |
| small ResNet, mean pool | 0.538 ± 0.068 | 0.457 ± 0.061 | 0.583 ± 0.118 | 0.379 ± 0.053 | 0.411 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 36.0 | 52.0 | 52.6 | 109.4 |
| small ResNet, mean pool | 40.2 | 47.8 | 67.6 | 94.4 |
