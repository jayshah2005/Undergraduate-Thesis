# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.553 ± 0.022 | 0.465 ± 0.115 | 0.620 ± 0.058 | 0.478 ± 0.027 | 0.468 ± 0.070 |
| small ResNet, mean pool | 0.525 ± 0.070 | 0.482 ± 0.120 | 0.557 ± 0.119 | 0.453 ± 0.071 | 0.463 ± 0.088 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 49.8 | 57.2 | 53.6 | 87.4 |
| small ResNet, mean pool | 51.6 | 55.4 | 62.4 | 78.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.515 ± 0.017 | 0.495 ± 0.103 | 0.540 ± 0.102 | 0.563 ± 0.016 | 0.522 ± 0.057 |
| small ResNet, mean pool | 0.481 ± 0.031 | 0.390 ± 0.141 | 0.591 ± 0.116 | 0.526 ± 0.034 | 0.438 ± 0.110 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 66.8 | 68.2 | 52.0 | 61.0 |
| small ResNet, mean pool | 52.6 | 82.4 | 46.2 | 66.8 |
