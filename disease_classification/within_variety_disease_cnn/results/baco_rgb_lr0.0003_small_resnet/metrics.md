# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.484 ± 0.045 | 0.452 ± 0.200 | 0.508 ± 0.208 | 0.409 ± 0.025 | 0.412 ± 0.109 |
| small ResNet, mean pool | 0.517 ± 0.044 | 0.404 ± 0.260 | 0.603 ± 0.242 | 0.434 ± 0.032 | 0.381 ± 0.163 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 48.4 | 58.6 | 69.4 | 71.6 |
| small ResNet, mean pool | 43.2 | 63.8 | 56.0 | 85.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.519 ± 0.020 | 0.473 ± 0.142 | 0.575 ± 0.135 | 0.571 ± 0.016 | 0.508 ± 0.087 |
| small ResNet, mean pool | 0.536 ± 0.037 | 0.521 ± 0.136 | 0.554 ± 0.124 | 0.583 ± 0.037 | 0.543 ± 0.079 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 63.8 | 71.2 | 48.0 | 65.0 |
| small ResNet, mean pool | 70.4 | 64.6 | 50.4 | 62.6 |
