# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.535 ± 0.079 | 0.443 ± 0.204 | 0.606 ± 0.100 | 0.445 ± 0.104 | 0.436 ± 0.153 |
| small ResNet + ECA, mean pool | 0.528 ± 0.067 | 0.634 ± 0.097 | 0.448 ± 0.116 | 0.469 ± 0.055 | 0.536 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 47.4 | 59.6 | 55.6 | 85.4 |
| small ResNet + ECA, mean pool | 67.8 | 39.2 | 77.8 | 63.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.506 ± 0.022 | 0.379 ± 0.201 | 0.657 ± 0.206 | 0.579 ± 0.043 | 0.431 ± 0.133 |
| small ResNet + ECA, mean pool | 0.493 ± 0.045 | 0.393 ± 0.176 | 0.612 ± 0.151 | 0.537 ± 0.069 | 0.440 ± 0.138 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 51.2 | 83.8 | 38.8 | 74.2 |
| small ResNet + ECA, mean pool | 53.0 | 82.0 | 43.8 | 69.2 |
