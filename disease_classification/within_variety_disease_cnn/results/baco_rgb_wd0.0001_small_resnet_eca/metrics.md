# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.527 ± 0.082 | 0.497 ± 0.181 | 0.549 ± 0.217 | 0.476 ± 0.098 | 0.466 ± 0.087 |
| small ResNet + ECA, mean pool | 0.527 ± 0.056 | 0.527 ± 0.096 | 0.526 ± 0.110 | 0.461 ± 0.060 | 0.488 ± 0.061 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 53.2 | 53.8 | 63.6 | 77.4 |
| small ResNet + ECA, mean pool | 56.4 | 50.6 | 66.8 | 74.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.528 ± 0.020 | 0.529 ± 0.137 | 0.527 ± 0.142 | 0.575 ± 0.022 | 0.543 ± 0.067 |
| small ResNet + ECA, mean pool | 0.527 ± 0.027 | 0.427 ± 0.135 | 0.648 ± 0.153 | 0.599 ± 0.055 | 0.487 ± 0.078 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 71.4 | 63.6 | 53.4 | 59.6 |
| small ResNet + ECA, mean pool | 57.6 | 77.4 | 39.8 | 73.2 |
