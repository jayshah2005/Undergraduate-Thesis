# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.506 ± 0.055 | 0.536 ± 0.197 | 0.482 ± 0.223 | 0.447 ± 0.038 | 0.471 ± 0.079 |
| small ResNet + ECA, mean pool | 0.483 ± 0.054 | 0.647 ± 0.147 | 0.359 ± 0.086 | 0.430 ± 0.052 | 0.514 ± 0.083 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 57.4 | 49.6 | 73.0 | 68.0 |
| small ResNet + ECA, mean pool | 69.2 | 37.8 | 90.4 | 50.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.490 ± 0.018 | 0.444 ± 0.109 | 0.545 ± 0.116 | 0.540 ± 0.018 | 0.482 ± 0.063 |
| small ResNet + ECA, mean pool | 0.502 ± 0.011 | 0.458 ± 0.086 | 0.556 ± 0.099 | 0.553 ± 0.012 | 0.497 ± 0.050 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 60.0 | 75.0 | 51.4 | 61.6 |
| small ResNet + ECA, mean pool | 61.8 | 73.2 | 50.2 | 62.8 |
