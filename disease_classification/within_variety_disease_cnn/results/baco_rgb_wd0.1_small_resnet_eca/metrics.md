# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.520 ± 0.087 | 0.518 ± 0.192 | 0.522 ± 0.236 | 0.473 ± 0.094 | 0.472 ± 0.087 |
| small ResNet + ECA, mean pool | 0.530 ± 0.050 | 0.535 ± 0.082 | 0.526 ± 0.072 | 0.462 ± 0.052 | 0.494 ± 0.059 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 55.4 | 51.6 | 67.4 | 73.6 |
| small ResNet + ECA, mean pool | 57.2 | 49.8 | 66.8 | 74.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.531 ± 0.019 | 0.536 ± 0.093 | 0.524 ± 0.097 | 0.575 ± 0.020 | 0.551 ± 0.048 |
| small ResNet + ECA, mean pool | 0.531 ± 0.032 | 0.439 ± 0.126 | 0.642 ± 0.136 | 0.599 ± 0.055 | 0.498 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 72.4 | 62.6 | 53.8 | 59.2 |
| small ResNet + ECA, mean pool | 59.2 | 75.8 | 40.4 | 72.6 |
