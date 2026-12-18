# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.415 ± 0.166 | 0.538 ± 0.161 | 0.401 ± 0.204 | 0.097 ± 0.009 | 0.160 ± 0.008 |
| small ResNet + ECA, mean pool | 0.409 ± 0.110 | 0.523 ± 0.129 | 0.396 ± 0.136 | 0.091 ± 0.009 | 0.154 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 14.0 | 12.0 | 134.2 | 89.8 |
| small ResNet + ECA, mean pool | 13.6 | 12.4 | 135.4 | 88.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.461 ± 0.062 | 0.382 ± 0.119 | 0.639 ± 0.090 | 0.700 ± 0.034 | 0.487 ± 0.102 |
| small ResNet + ECA, mean pool | 0.519 ± 0.055 | 0.511 ± 0.096 | 0.538 ± 0.108 | 0.714 ± 0.042 | 0.592 ± 0.068 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 66.0 | 107.0 | 27.8 | 49.2 |
| small ResNet + ECA, mean pool | 88.4 | 84.6 | 35.6 | 41.4 |
