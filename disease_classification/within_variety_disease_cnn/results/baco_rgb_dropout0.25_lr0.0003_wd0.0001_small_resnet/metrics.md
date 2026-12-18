# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.517 ± 0.044 | 0.331 ± 0.162 | 0.658 ± 0.170 | 0.432 ± 0.055 | 0.353 ± 0.120 |
| small ResNet, mean pool | 0.551 ± 0.048 | 0.299 ± 0.204 | 0.742 ± 0.218 | 0.503 ± 0.091 | 0.330 ± 0.159 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 35.4 | 71.6 | 48.2 | 92.8 |
| small ResNet, mean pool | 32.0 | 75.0 | 36.4 | 104.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.543 ± 0.017 | 0.530 ± 0.061 | 0.558 ± 0.083 | 0.591 ± 0.025 | 0.557 ± 0.029 |
| small ResNet, mean pool | 0.531 ± 0.012 | 0.548 ± 0.127 | 0.510 ± 0.137 | 0.575 ± 0.018 | 0.553 ± 0.067 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 71.6 | 63.4 | 50.0 | 63.0 |
| small ResNet, mean pool | 74.0 | 61.0 | 55.4 | 57.6 |
