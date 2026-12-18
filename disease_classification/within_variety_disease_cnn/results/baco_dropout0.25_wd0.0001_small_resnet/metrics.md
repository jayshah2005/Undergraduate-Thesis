# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.565 ± 0.014 | 0.536 ± 0.087 | 0.587 ± 0.075 | 0.497 ± 0.014 | 0.513 ± 0.038 |
| small ResNet, mean pool | 0.537 ± 0.050 | 0.540 ± 0.114 | 0.535 ± 0.075 | 0.467 ± 0.047 | 0.498 ± 0.072 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 57.4 | 49.6 | 58.2 | 82.8 |
| small ResNet, mean pool | 57.8 | 49.2 | 65.6 | 75.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.490 ± 0.014 | 0.447 ± 0.089 | 0.540 ± 0.096 | 0.538 ± 0.014 | 0.484 ± 0.055 |
| small ResNet, mean pool | 0.506 ± 0.013 | 0.535 ± 0.123 | 0.473 ± 0.151 | 0.550 ± 0.019 | 0.536 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 60.4 | 74.6 | 52.0 | 61.0 |
| small ResNet, mean pool | 72.2 | 62.8 | 59.6 | 53.4 |
