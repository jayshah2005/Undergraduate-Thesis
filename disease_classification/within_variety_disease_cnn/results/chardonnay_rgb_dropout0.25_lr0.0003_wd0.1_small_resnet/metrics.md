# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.573 ± 0.027 | 0.534 ± 0.054 | 0.609 ± 0.073 | 0.568 ± 0.035 | 0.549 ± 0.029 |
| small ResNet, mean pool | 0.557 ± 0.016 | 0.498 ± 0.048 | 0.613 ± 0.046 | 0.551 ± 0.020 | 0.522 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 65.2 | 56.8 | 50.0 | 78.0 |
| small ResNet, mean pool | 60.8 | 61.2 | 49.6 | 78.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.563 ± 0.056 | 0.509 ± 0.085 | 0.593 ± 0.125 | 0.412 ± 0.048 | 0.450 ± 0.028 |
| small ResNet, mean pool | 0.566 ± 0.069 | 0.505 ± 0.148 | 0.600 ± 0.145 | 0.410 ± 0.065 | 0.444 ± 0.088 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 44.8 | 43.2 | 66.0 | 96.0 |
| small ResNet, mean pool | 44.4 | 43.6 | 64.8 | 97.2 |
