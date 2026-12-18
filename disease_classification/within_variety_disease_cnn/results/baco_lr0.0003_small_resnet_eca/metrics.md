# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.487 ± 0.065 | 0.542 ± 0.108 | 0.445 ± 0.102 | 0.427 ± 0.057 | 0.475 ± 0.067 |
| small ResNet + ECA, mean pool | 0.501 ± 0.051 | 0.520 ± 0.182 | 0.487 ± 0.151 | 0.432 ± 0.056 | 0.463 ± 0.093 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 58.0 | 49.0 | 78.2 | 62.8 |
| small ResNet + ECA, mean pool | 55.6 | 51.4 | 72.4 | 68.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.493 ± 0.026 | 0.489 ± 0.078 | 0.497 ± 0.116 | 0.540 ± 0.034 | 0.510 ± 0.041 |
| small ResNet + ECA, mean pool | 0.496 ± 0.017 | 0.446 ± 0.135 | 0.556 ± 0.131 | 0.545 ± 0.013 | 0.481 ± 0.087 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 66.0 | 69.0 | 56.8 | 56.2 |
| small ResNet + ECA, mean pool | 60.2 | 74.8 | 50.2 | 62.8 |
