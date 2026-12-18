# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.567 ± 0.017 | 0.431 ± 0.081 | 0.697 ± 0.088 | 0.581 ± 0.037 | 0.489 ± 0.050 |
| small ResNet + ECA, mean pool | 0.537 ± 0.048 | 0.418 ± 0.099 | 0.650 ± 0.050 | 0.527 ± 0.071 | 0.464 ± 0.089 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 52.6 | 69.4 | 38.8 | 89.2 |
| small ResNet + ECA, mean pool | 51.0 | 71.0 | 44.8 | 83.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.598 ± 0.027 | 0.466 ± 0.053 | 0.670 ± 0.046 | 0.435 ± 0.033 | 0.449 ± 0.036 |
| small ResNet + ECA, mean pool | 0.593 ± 0.030 | 0.448 ± 0.039 | 0.672 ± 0.045 | 0.427 ± 0.034 | 0.436 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 41.0 | 47.0 | 53.4 | 108.6 |
| small ResNet + ECA, mean pool | 39.4 | 48.6 | 53.2 | 108.8 |
