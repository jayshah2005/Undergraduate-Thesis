# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.555 ± 0.125 | 0.331 ± 0.175 | 0.581 ± 0.158 | 0.082 ± 0.020 | 0.129 ± 0.033 |
| small ResNet, mean pool | 0.574 ± 0.188 | 0.292 ± 0.215 | 0.607 ± 0.234 | 0.076 ± 0.013 | 0.115 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 8.6 | 17.4 | 93.8 | 130.2 |
| small ResNet, mean pool | 7.6 | 18.4 | 88.0 | 136.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.478 ± 0.034 | 0.434 ± 0.051 | 0.579 ± 0.052 | 0.698 ± 0.028 | 0.534 ± 0.044 |
| small ResNet, mean pool | 0.465 ± 0.019 | 0.416 ± 0.035 | 0.574 ± 0.075 | 0.688 ± 0.028 | 0.518 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 75.0 | 98.0 | 32.4 | 44.6 |
| small ResNet, mean pool | 72.0 | 101.0 | 32.8 | 44.2 |
