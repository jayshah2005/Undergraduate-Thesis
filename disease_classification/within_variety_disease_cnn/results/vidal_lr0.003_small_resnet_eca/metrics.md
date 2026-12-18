# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.398 ± 0.097 | 0.523 ± 0.140 | 0.383 ± 0.122 | 0.089 ± 0.011 | 0.152 ± 0.021 |
| small ResNet + ECA, mean pool | 0.434 ± 0.129 | 0.385 ± 0.205 | 0.439 ± 0.165 | 0.070 ± 0.022 | 0.118 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 13.6 | 12.4 | 138.2 | 85.8 |
| small ResNet + ECA, mean pool | 10.0 | 16.0 | 125.6 | 98.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.487 ± 0.075 | 0.420 ± 0.185 | 0.639 ± 0.208 | 0.734 ± 0.068 | 0.511 ± 0.149 |
| small ResNet + ECA, mean pool | 0.502 ± 0.018 | 0.464 ± 0.048 | 0.587 ± 0.101 | 0.719 ± 0.034 | 0.562 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 72.6 | 100.4 | 27.8 | 49.2 |
| small ResNet + ECA, mean pool | 80.2 | 92.8 | 31.8 | 45.2 |
