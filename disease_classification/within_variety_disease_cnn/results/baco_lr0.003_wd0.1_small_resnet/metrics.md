# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.529 ± 0.067 | 0.548 ± 0.075 | 0.515 ± 0.145 | 0.469 ± 0.056 | 0.501 ± 0.042 |
| small ResNet, mean pool | 0.560 ± 0.030 | 0.535 ± 0.086 | 0.579 ± 0.066 | 0.491 ± 0.029 | 0.509 ± 0.049 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58.6 | 48.4 | 68.4 | 72.6 |
| small ResNet, mean pool | 57.2 | 49.8 | 59.4 | 81.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.509 ± 0.031 | 0.419 ± 0.068 | 0.616 ± 0.111 | 0.571 ± 0.041 | 0.479 ± 0.043 |
| small ResNet, mean pool | 0.505 ± 0.034 | 0.508 ± 0.184 | 0.501 ± 0.213 | 0.554 ± 0.040 | 0.516 ± 0.083 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 56.6 | 78.4 | 43.4 | 69.6 |
| small ResNet, mean pool | 68.6 | 66.4 | 56.4 | 56.6 |
