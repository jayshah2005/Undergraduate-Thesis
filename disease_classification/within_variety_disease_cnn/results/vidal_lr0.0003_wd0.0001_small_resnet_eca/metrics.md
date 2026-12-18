# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.459 ± 0.162 | 0.431 ± 0.201 | 0.463 ± 0.200 | 0.082 ± 0.024 | 0.136 ± 0.044 |
| small ResNet + ECA, mean pool | 0.454 ± 0.156 | 0.454 ± 0.150 | 0.454 ± 0.191 | 0.089 ± 0.007 | 0.146 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 11.2 | 14.8 | 120.4 | 103.6 |
| small ResNet + ECA, mean pool | 11.8 | 14.2 | 122.4 | 101.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.465 ± 0.025 | 0.400 ± 0.053 | 0.610 ± 0.069 | 0.698 ± 0.023 | 0.507 ± 0.044 |
| small ResNet + ECA, mean pool | 0.492 ± 0.017 | 0.461 ± 0.024 | 0.561 ± 0.084 | 0.704 ± 0.032 | 0.557 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 69.2 | 103.8 | 30.0 | 47.0 |
| small ResNet + ECA, mean pool | 79.8 | 93.2 | 33.8 | 43.2 |
