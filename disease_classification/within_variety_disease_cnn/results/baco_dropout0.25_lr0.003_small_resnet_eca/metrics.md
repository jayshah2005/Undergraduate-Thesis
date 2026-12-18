# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.567 ± 0.028 | 0.649 ± 0.111 | 0.505 ± 0.114 | 0.501 ± 0.022 | 0.561 ± 0.040 |
| small ResNet + ECA, mean pool | 0.530 ± 0.035 | 0.585 ± 0.136 | 0.488 ± 0.101 | 0.463 ± 0.032 | 0.512 ± 0.069 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 69.4 | 37.6 | 69.8 | 71.2 |
| small ResNet + ECA, mean pool | 62.6 | 44.4 | 72.2 | 68.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.512 ± 0.018 | 0.434 ± 0.126 | 0.605 ± 0.152 | 0.576 ± 0.036 | 0.484 ± 0.077 |
| small ResNet + ECA, mean pool | 0.502 ± 0.019 | 0.476 ± 0.171 | 0.535 ± 0.221 | 0.558 ± 0.031 | 0.497 ± 0.089 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 58.6 | 76.4 | 44.6 | 68.4 |
| small ResNet + ECA, mean pool | 64.2 | 70.8 | 52.6 | 60.4 |
