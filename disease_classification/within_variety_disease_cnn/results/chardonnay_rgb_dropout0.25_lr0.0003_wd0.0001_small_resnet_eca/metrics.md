# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.563 ± 0.023 | 0.439 ± 0.060 | 0.681 ± 0.055 | 0.569 ± 0.032 | 0.494 ± 0.041 |
| small ResNet + ECA, mean pool | 0.558 ± 0.031 | 0.415 ± 0.102 | 0.694 ± 0.045 | 0.559 ± 0.038 | 0.473 ± 0.080 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 53.6 | 68.4 | 40.8 | 87.2 |
| small ResNet + ECA, mean pool | 50.6 | 71.4 | 39.2 | 88.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.622 ± 0.031 | 0.448 ± 0.044 | 0.717 ± 0.066 | 0.467 ± 0.038 | 0.455 ± 0.020 |
| small ResNet + ECA, mean pool | 0.590 ± 0.036 | 0.509 ± 0.075 | 0.635 ± 0.085 | 0.434 ± 0.033 | 0.466 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 39.4 | 48.6 | 45.8 | 116.2 |
| small ResNet + ECA, mean pool | 44.8 | 43.2 | 59.2 | 102.8 |
