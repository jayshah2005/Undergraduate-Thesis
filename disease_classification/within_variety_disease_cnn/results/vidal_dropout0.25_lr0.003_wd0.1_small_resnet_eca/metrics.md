# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.366 ± 0.057 | 0.554 ± 0.058 | 0.344 ± 0.069 | 0.089 ± 0.004 | 0.154 ± 0.007 |
| small ResNet + ECA, mean pool | 0.502 ± 0.146 | 0.415 ± 0.123 | 0.512 ± 0.177 | 0.092 ± 0.011 | 0.148 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 14.4 | 11.6 | 147.0 | 77.0 |
| small ResNet + ECA, mean pool | 10.8 | 15.2 | 109.2 | 114.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.507 ± 0.040 | 0.461 ± 0.068 | 0.610 ± 0.086 | 0.728 ± 0.036 | 0.562 ± 0.055 |
| small ResNet + ECA, mean pool | 0.493 ± 0.037 | 0.461 ± 0.077 | 0.564 ± 0.095 | 0.705 ± 0.032 | 0.555 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 79.8 | 93.2 | 30.0 | 47.0 |
| small ResNet + ECA, mean pool | 79.8 | 93.2 | 33.6 | 43.4 |
