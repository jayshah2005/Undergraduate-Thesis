# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.523 ± 0.046 | 0.574 ± 0.174 | 0.485 ± 0.204 | 0.464 ± 0.028 | 0.501 ± 0.064 |
| small ResNet, mean pool | 0.507 ± 0.009 | 0.516 ± 0.192 | 0.501 ± 0.149 | 0.434 ± 0.027 | 0.462 ± 0.094 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 61.4 | 45.6 | 72.6 | 68.4 |
| small ResNet, mean pool | 55.2 | 51.8 | 70.4 | 70.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.518 ± 0.023 | 0.436 ± 0.094 | 0.616 ± 0.068 | 0.574 ± 0.015 | 0.491 ± 0.069 |
| small ResNet, mean pool | 0.535 ± 0.017 | 0.461 ± 0.127 | 0.623 ± 0.121 | 0.597 ± 0.021 | 0.511 ± 0.079 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58.8 | 76.2 | 43.4 | 69.6 |
| small ResNet, mean pool | 62.2 | 72.8 | 42.6 | 70.4 |
