# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.581 ± 0.030 | 0.445 ± 0.081 | 0.684 ± 0.089 | 0.522 ± 0.046 | 0.475 ± 0.046 |
| small ResNet + ECA, mean pool | 0.543 ± 0.046 | 0.613 ± 0.088 | 0.489 ± 0.123 | 0.481 ± 0.036 | 0.535 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 47.6 | 59.4 | 44.6 | 96.4 |
| small ResNet + ECA, mean pool | 65.6 | 41.4 | 72.0 | 69.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.530 ± 0.019 | 0.538 ± 0.092 | 0.520 ± 0.092 | 0.573 ± 0.020 | 0.552 ± 0.048 |
| small ResNet + ECA, mean pool | 0.518 ± 0.015 | 0.419 ± 0.046 | 0.635 ± 0.033 | 0.578 ± 0.014 | 0.485 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 72.6 | 62.4 | 54.2 | 58.8 |
| small ResNet + ECA, mean pool | 56.6 | 78.4 | 41.2 | 71.8 |
