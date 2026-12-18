# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.506 ± 0.053 | 0.432 ± 0.044 | 0.562 ± 0.074 | 0.430 ± 0.055 | 0.430 ± 0.047 |
| small ResNet + ECA, mean pool | 0.531 ± 0.035 | 0.374 ± 0.238 | 0.651 ± 0.217 | 0.447 ± 0.037 | 0.377 ± 0.144 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 46.2 | 60.8 | 61.8 | 79.2 |
| small ResNet + ECA, mean pool | 40.0 | 67.0 | 49.2 | 91.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.534 ± 0.021 | 0.545 ± 0.061 | 0.520 ± 0.105 | 0.579 ± 0.031 | 0.559 ± 0.024 |
| small ResNet + ECA, mean pool | 0.526 ± 0.022 | 0.439 ± 0.123 | 0.630 ± 0.121 | 0.589 ± 0.029 | 0.495 ± 0.068 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 73.6 | 61.4 | 54.2 | 58.8 |
| small ResNet + ECA, mean pool | 59.2 | 75.8 | 41.8 | 71.2 |
