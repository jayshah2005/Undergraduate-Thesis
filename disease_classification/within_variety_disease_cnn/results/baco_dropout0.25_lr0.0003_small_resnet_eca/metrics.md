# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.509 ± 0.058 | 0.531 ± 0.205 | 0.492 ± 0.227 | 0.449 ± 0.046 | 0.468 ± 0.096 |
| small ResNet + ECA, mean pool | 0.487 ± 0.047 | 0.639 ± 0.130 | 0.372 ± 0.091 | 0.434 ± 0.043 | 0.514 ± 0.069 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 56.8 | 50.2 | 71.6 | 69.4 |
| small ResNet + ECA, mean pool | 68.4 | 38.6 | 88.6 | 52.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.499 ± 0.019 | 0.444 ± 0.117 | 0.565 ± 0.109 | 0.549 ± 0.013 | 0.485 ± 0.069 |
| small ResNet + ECA, mean pool | 0.499 ± 0.015 | 0.450 ± 0.105 | 0.558 ± 0.107 | 0.549 ± 0.013 | 0.489 ± 0.067 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 60.0 | 75.0 | 49.2 | 63.8 |
| small ResNet + ECA, mean pool | 60.8 | 74.2 | 50.0 | 63.0 |
