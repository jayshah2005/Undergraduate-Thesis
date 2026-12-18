# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.560 ± 0.027 | 0.593 ± 0.127 | 0.535 ± 0.122 | 0.493 ± 0.021 | 0.533 ± 0.049 |
| small ResNet + ECA, mean pool | 0.527 ± 0.053 | 0.555 ± 0.103 | 0.505 ± 0.062 | 0.458 ± 0.051 | 0.501 ± 0.069 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 63.4 | 43.6 | 65.6 | 75.4 |
| small ResNet + ECA, mean pool | 59.4 | 47.6 | 69.8 | 71.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.510 ± 0.013 | 0.464 ± 0.121 | 0.566 ± 0.118 | 0.562 ± 0.007 | 0.500 ± 0.081 |
| small ResNet + ECA, mean pool | 0.498 ± 0.014 | 0.430 ± 0.188 | 0.579 ± 0.194 | 0.553 ± 0.012 | 0.462 ± 0.126 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 62.6 | 72.4 | 49.0 | 64.0 |
| small ResNet + ECA, mean pool | 58.0 | 77.0 | 47.6 | 65.4 |
