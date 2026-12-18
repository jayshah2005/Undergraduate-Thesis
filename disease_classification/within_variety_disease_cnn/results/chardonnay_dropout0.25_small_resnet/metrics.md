# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.562 ± 0.022 | 0.513 ± 0.048 | 0.609 ± 0.033 | 0.556 ± 0.023 | 0.533 ± 0.034 |
| small ResNet, mean pool | 0.522 ± 0.030 | 0.551 ± 0.085 | 0.494 ± 0.114 | 0.511 ± 0.026 | 0.527 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 62.6 | 59.4 | 50.0 | 78.0 |
| small ResNet, mean pool | 67.2 | 54.8 | 64.8 | 63.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.571 ± 0.058 | 0.491 ± 0.059 | 0.615 ± 0.109 | 0.417 ± 0.053 | 0.447 ± 0.032 |
| small ResNet, mean pool | 0.539 ± 0.033 | 0.477 ± 0.070 | 0.573 ± 0.072 | 0.378 ± 0.028 | 0.420 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 43.2 | 44.8 | 62.4 | 99.6 |
| small ResNet, mean pool | 42.0 | 46.0 | 69.2 | 92.8 |
