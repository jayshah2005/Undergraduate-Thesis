# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.493 ± 0.074 | 0.536 ± 0.114 | 0.460 ± 0.136 | 0.435 ± 0.068 | 0.475 ± 0.066 |
| small ResNet + ECA, mean pool | 0.506 ± 0.038 | 0.557 ± 0.153 | 0.468 ± 0.157 | 0.444 ± 0.027 | 0.486 ± 0.066 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 57.4 | 49.6 | 76.2 | 64.8 |
| small ResNet + ECA, mean pool | 59.6 | 47.4 | 75.0 | 66.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.491 ± 0.025 | 0.481 ± 0.077 | 0.503 ± 0.115 | 0.539 ± 0.032 | 0.505 ± 0.040 |
| small ResNet + ECA, mean pool | 0.503 ± 0.019 | 0.453 ± 0.140 | 0.563 ± 0.126 | 0.552 ± 0.009 | 0.489 ± 0.091 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 65.0 | 70.0 | 56.2 | 56.8 |
| small ResNet + ECA, mean pool | 61.2 | 73.8 | 49.4 | 63.6 |
