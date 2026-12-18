# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.512 ± 0.048 | 0.381 ± 0.057 | 0.611 ± 0.117 | 0.434 ± 0.045 | 0.402 ± 0.029 |
| small ResNet + ECA, mean pool | 0.523 ± 0.039 | 0.366 ± 0.229 | 0.643 ± 0.224 | 0.439 ± 0.035 | 0.369 ± 0.136 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 40.8 | 66.2 | 54.8 | 86.2 |
| small ResNet + ECA, mean pool | 39.2 | 67.8 | 50.4 | 90.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.540 ± 0.017 | 0.541 ± 0.066 | 0.538 ± 0.083 | 0.585 ± 0.024 | 0.560 ± 0.032 |
| small ResNet + ECA, mean pool | 0.529 ± 0.023 | 0.444 ± 0.116 | 0.630 ± 0.106 | 0.591 ± 0.027 | 0.501 ± 0.066 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 73.0 | 62.0 | 52.2 | 60.8 |
| small ResNet + ECA, mean pool | 60.0 | 75.0 | 41.8 | 71.2 |
