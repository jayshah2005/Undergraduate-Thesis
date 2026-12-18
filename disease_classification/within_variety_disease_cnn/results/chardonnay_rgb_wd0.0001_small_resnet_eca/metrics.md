# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.575 ± 0.015 | 0.477 ± 0.034 | 0.669 ± 0.041 | 0.579 ± 0.022 | 0.522 ± 0.021 |
| small ResNet + ECA, mean pool | 0.553 ± 0.031 | 0.474 ± 0.083 | 0.628 ± 0.097 | 0.552 ± 0.040 | 0.506 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 58.2 | 63.8 | 42.4 | 85.6 |
| small ResNet + ECA, mean pool | 57.8 | 64.2 | 47.6 | 80.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.613 ± 0.026 | 0.482 ± 0.055 | 0.684 ± 0.061 | 0.455 ± 0.030 | 0.466 ± 0.026 |
| small ResNet + ECA, mean pool | 0.618 ± 0.027 | 0.514 ± 0.078 | 0.675 ± 0.058 | 0.463 ± 0.033 | 0.485 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 42.4 | 45.6 | 51.2 | 110.8 |
| small ResNet + ECA, mean pool | 45.2 | 42.8 | 52.6 | 109.4 |
