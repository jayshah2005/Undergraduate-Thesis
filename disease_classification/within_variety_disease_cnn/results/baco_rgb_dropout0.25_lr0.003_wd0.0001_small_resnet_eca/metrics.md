# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.584 ± 0.028 | 0.469 ± 0.086 | 0.671 ± 0.094 | 0.526 ± 0.044 | 0.490 ± 0.048 |
| small ResNet + ECA, mean pool | 0.544 ± 0.056 | 0.637 ± 0.119 | 0.472 ± 0.121 | 0.481 ± 0.047 | 0.544 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 50.2 | 56.8 | 46.4 | 94.6 |
| small ResNet + ECA, mean pool | 68.2 | 38.8 | 74.4 | 66.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.522 ± 0.019 | 0.520 ± 0.072 | 0.524 ± 0.050 | 0.565 ± 0.013 | 0.540 ± 0.044 |
| small ResNet + ECA, mean pool | 0.521 ± 0.014 | 0.470 ± 0.067 | 0.582 ± 0.060 | 0.573 ± 0.012 | 0.514 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 70.2 | 64.8 | 53.8 | 59.2 |
| small ResNet + ECA, mean pool | 63.4 | 71.6 | 47.2 | 65.8 |
