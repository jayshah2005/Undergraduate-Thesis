# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.544 ± 0.058 | 0.540 ± 0.158 | 0.548 ± 0.131 | 0.477 ± 0.067 | 0.499 ± 0.085 |
| small ResNet, mean pool | 0.519 ± 0.019 | 0.570 ± 0.109 | 0.481 ± 0.084 | 0.453 ± 0.022 | 0.502 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 57.8 | 49.2 | 63.8 | 77.2 |
| small ResNet, mean pool | 61.0 | 46.0 | 73.2 | 67.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.528 ± 0.029 | 0.446 ± 0.156 | 0.627 ± 0.154 | 0.590 ± 0.037 | 0.496 ± 0.098 |
| small ResNet, mean pool | 0.527 ± 0.015 | 0.436 ± 0.026 | 0.637 ± 0.017 | 0.589 ± 0.018 | 0.501 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 60.2 | 74.8 | 42.2 | 70.8 |
| small ResNet, mean pool | 58.8 | 76.2 | 41.0 | 72.0 |
