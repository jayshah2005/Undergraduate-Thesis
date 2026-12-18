# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.491 ± 0.067 | 0.521 ± 0.133 | 0.468 ± 0.146 | 0.431 ± 0.060 | 0.465 ± 0.070 |
| small ResNet + ECA, mean pool | 0.495 ± 0.070 | 0.527 ± 0.170 | 0.471 ± 0.102 | 0.425 ± 0.072 | 0.466 ± 0.108 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 55.8 | 51.2 | 75.0 | 66.0 |
| small ResNet + ECA, mean pool | 56.4 | 50.6 | 74.6 | 66.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.492 ± 0.029 | 0.516 ± 0.114 | 0.464 ± 0.129 | 0.536 ± 0.034 | 0.520 ± 0.062 |
| small ResNet + ECA, mean pool | 0.502 ± 0.020 | 0.459 ± 0.151 | 0.552 ± 0.138 | 0.549 ± 0.012 | 0.490 ± 0.097 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 69.6 | 65.4 | 60.6 | 52.4 |
| small ResNet + ECA, mean pool | 62.0 | 73.0 | 50.6 | 62.4 |
