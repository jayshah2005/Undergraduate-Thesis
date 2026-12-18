# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.539 ± 0.014 | 0.472 ± 0.075 | 0.603 ± 0.087 | 0.534 ± 0.020 | 0.498 ± 0.038 |
| small ResNet + ECA, mean pool | 0.545 ± 0.031 | 0.500 ± 0.049 | 0.588 ± 0.043 | 0.536 ± 0.036 | 0.517 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 57.6 | 64.4 | 50.8 | 77.2 |
| small ResNet + ECA, mean pool | 61.0 | 61.0 | 52.8 | 75.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.619 ± 0.026 | 0.430 ± 0.120 | 0.722 ± 0.046 | 0.451 ± 0.050 | 0.436 ± 0.086 |
| small ResNet + ECA, mean pool | 0.618 ± 0.046 | 0.532 ± 0.096 | 0.665 ± 0.122 | 0.473 ± 0.044 | 0.493 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 37.8 | 50.2 | 45.0 | 117.0 |
| small ResNet + ECA, mean pool | 46.8 | 41.2 | 54.2 | 107.8 |
