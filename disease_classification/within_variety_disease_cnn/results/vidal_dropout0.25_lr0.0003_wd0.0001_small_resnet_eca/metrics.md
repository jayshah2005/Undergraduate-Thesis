# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.432 ± 0.163 | 0.546 ± 0.162 | 0.419 ± 0.200 | 0.100 ± 0.009 | 0.166 ± 0.012 |
| small ResNet + ECA, mean pool | 0.421 ± 0.121 | 0.531 ± 0.123 | 0.408 ± 0.148 | 0.095 ± 0.008 | 0.160 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 14.2 | 11.8 | 130.2 | 93.8 |
| small ResNet + ECA, mean pool | 13.8 | 12.2 | 132.6 | 91.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.450 ± 0.073 | 0.360 ± 0.135 | 0.655 ± 0.087 | 0.694 ± 0.045 | 0.465 ± 0.117 |
| small ResNet + ECA, mean pool | 0.515 ± 0.052 | 0.514 ± 0.081 | 0.517 ± 0.101 | 0.706 ± 0.040 | 0.592 ± 0.061 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 62.2 | 110.8 | 26.6 | 50.4 |
| small ResNet + ECA, mean pool | 89.0 | 84.0 | 37.2 | 39.8 |
