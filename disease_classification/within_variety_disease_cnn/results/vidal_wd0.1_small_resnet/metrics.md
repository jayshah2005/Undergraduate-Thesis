# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.474 ± 0.070 | 0.415 ± 0.107 | 0.481 ± 0.090 | 0.084 ± 0.009 | 0.140 ± 0.017 |
| small ResNet, mean pool | 0.467 ± 0.106 | 0.469 ± 0.134 | 0.467 ± 0.128 | 0.093 ± 0.018 | 0.154 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 10.8 | 15.2 | 116.2 | 107.8 |
| small ResNet, mean pool | 12.2 | 13.8 | 119.4 | 104.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.478 ± 0.056 | 0.415 ± 0.136 | 0.621 ± 0.150 | 0.715 ± 0.031 | 0.512 ± 0.125 |
| small ResNet, mean pool | 0.497 ± 0.019 | 0.466 ± 0.049 | 0.566 ± 0.067 | 0.708 ± 0.019 | 0.560 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 71.8 | 101.2 | 29.2 | 47.8 |
| small ResNet, mean pool | 80.6 | 92.4 | 33.4 | 43.6 |
