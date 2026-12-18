# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.522 ± 0.016 | 0.460 ± 0.103 | 0.569 ± 0.077 | 0.445 ± 0.022 | 0.448 ± 0.066 |
| small ResNet + ECA, mean pool | 0.546 ± 0.048 | 0.593 ± 0.116 | 0.511 ± 0.050 | 0.476 ± 0.047 | 0.526 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 49.2 | 57.8 | 60.8 | 80.2 |
| small ResNet + ECA, mean pool | 63.4 | 43.6 | 69.0 | 72.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.514 ± 0.018 | 0.513 ± 0.165 | 0.515 ± 0.186 | 0.562 ± 0.020 | 0.523 ± 0.091 |
| small ResNet + ECA, mean pool | 0.513 ± 0.017 | 0.431 ± 0.114 | 0.611 ± 0.161 | 0.577 ± 0.033 | 0.484 ± 0.062 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 69.2 | 65.8 | 54.8 | 58.2 |
| small ResNet + ECA, mean pool | 58.2 | 76.8 | 44.0 | 69.0 |
