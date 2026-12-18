# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.350 ± 0.099 | 0.562 ± 0.123 | 0.325 ± 0.122 | 0.088 ± 0.010 | 0.151 ± 0.019 |
| small ResNet, mean pool | 0.466 ± 0.114 | 0.492 ± 0.113 | 0.463 ± 0.133 | 0.098 ± 0.023 | 0.163 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 14.6 | 11.4 | 151.2 | 72.8 |
| small ResNet, mean pool | 12.8 | 13.2 | 120.4 | 103.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.483 ± 0.052 | 0.427 ± 0.115 | 0.610 ± 0.116 | 0.712 ± 0.032 | 0.526 ± 0.094 |
| small ResNet, mean pool | 0.482 ± 0.053 | 0.440 ± 0.113 | 0.577 ± 0.115 | 0.701 ± 0.035 | 0.534 ± 0.088 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 73.8 | 99.2 | 30.0 | 47.0 |
| small ResNet, mean pool | 76.2 | 96.8 | 32.6 | 44.4 |
