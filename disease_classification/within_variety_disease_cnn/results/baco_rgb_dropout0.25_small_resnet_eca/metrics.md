# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.527 ± 0.042 | 0.456 ± 0.084 | 0.580 ± 0.096 | 0.453 ± 0.044 | 0.452 ± 0.053 |
| small ResNet + ECA, mean pool | 0.529 ± 0.037 | 0.366 ± 0.231 | 0.652 ± 0.211 | 0.441 ± 0.045 | 0.372 ± 0.145 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 48.8 | 58.2 | 59.2 | 81.8 |
| small ResNet + ECA, mean pool | 39.2 | 67.8 | 49.0 | 92.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.545 ± 0.015 | 0.551 ± 0.089 | 0.538 ± 0.096 | 0.589 ± 0.020 | 0.566 ± 0.043 |
| small ResNet + ECA, mean pool | 0.528 ± 0.024 | 0.437 ± 0.116 | 0.637 ± 0.113 | 0.592 ± 0.031 | 0.496 ± 0.066 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 74.4 | 60.6 | 52.2 | 60.8 |
| small ResNet + ECA, mean pool | 59.0 | 76.0 | 41.0 | 72.0 |
