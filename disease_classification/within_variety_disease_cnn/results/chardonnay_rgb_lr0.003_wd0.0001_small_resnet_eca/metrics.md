# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.554 ± 0.030 | 0.459 ± 0.052 | 0.644 ± 0.032 | 0.550 ± 0.037 | 0.500 ± 0.044 |
| small ResNet + ECA, mean pool | 0.540 ± 0.028 | 0.459 ± 0.048 | 0.617 ± 0.043 | 0.533 ± 0.034 | 0.493 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 56.0 | 66.0 | 45.6 | 82.4 |
| small ResNet + ECA, mean pool | 56.0 | 66.0 | 49.0 | 79.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.631 ± 0.007 | 0.393 ± 0.146 | 0.760 ± 0.088 | 0.471 ± 0.008 | 0.418 ± 0.085 |
| small ResNet + ECA, mean pool | 0.618 ± 0.020 | 0.461 ± 0.102 | 0.704 ± 0.074 | 0.459 ± 0.023 | 0.455 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 34.6 | 53.4 | 38.8 | 123.2 |
| small ResNet + ECA, mean pool | 40.6 | 47.4 | 48.0 | 114.0 |
