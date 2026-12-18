# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.458 ± 0.168 | 0.469 ± 0.160 | 0.457 ± 0.205 | 0.093 ± 0.008 | 0.152 ± 0.010 |
| small ResNet + ECA, mean pool | 0.458 ± 0.145 | 0.446 ± 0.155 | 0.460 ± 0.178 | 0.088 ± 0.011 | 0.145 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 12.2 | 13.8 | 121.6 | 102.4 |
| small ResNet + ECA, mean pool | 11.6 | 14.4 | 121.0 | 103.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.467 ± 0.032 | 0.401 ± 0.071 | 0.616 ± 0.081 | 0.702 ± 0.022 | 0.507 ± 0.059 |
| small ResNet + ECA, mean pool | 0.487 ± 0.020 | 0.425 ± 0.050 | 0.626 ± 0.079 | 0.721 ± 0.026 | 0.533 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 69.4 | 103.6 | 29.6 | 47.4 |
| small ResNet + ECA, mean pool | 73.6 | 99.4 | 28.8 | 48.2 |
