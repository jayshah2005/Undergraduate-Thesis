# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.452 ± 0.173 | 0.454 ± 0.213 | 0.452 ± 0.217 | 0.084 ± 0.018 | 0.139 ± 0.037 |
| small ResNet + ECA, mean pool | 0.446 ± 0.152 | 0.462 ± 0.141 | 0.444 ± 0.185 | 0.089 ± 0.007 | 0.146 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 11.8 | 14.2 | 122.8 | 101.2 |
| small ResNet + ECA, mean pool | 12.0 | 14.0 | 124.6 | 99.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.456 ± 0.035 | 0.390 ± 0.057 | 0.605 ± 0.067 | 0.689 ± 0.035 | 0.496 ± 0.052 |
| small ResNet + ECA, mean pool | 0.490 ± 0.017 | 0.435 ± 0.051 | 0.613 ± 0.077 | 0.718 ± 0.023 | 0.540 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 67.4 | 105.6 | 30.4 | 46.6 |
| small ResNet + ECA, mean pool | 75.2 | 97.8 | 29.8 | 47.2 |
