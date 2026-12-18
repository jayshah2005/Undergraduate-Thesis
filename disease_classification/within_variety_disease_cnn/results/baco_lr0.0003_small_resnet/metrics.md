# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.552 ± 0.056 | 0.477 ± 0.154 | 0.610 ± 0.161 | 0.486 ± 0.049 | 0.469 ± 0.095 |
| small ResNet, mean pool | 0.499 ± 0.078 | 0.536 ± 0.235 | 0.471 ± 0.104 | 0.418 ± 0.096 | 0.463 ± 0.154 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 51.0 | 56.0 | 55.0 | 86.0 |
| small ResNet, mean pool | 57.4 | 49.6 | 74.6 | 66.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.509 ± 0.013 | 0.431 ± 0.117 | 0.602 ± 0.149 | 0.572 ± 0.035 | 0.481 ± 0.073 |
| small ResNet, mean pool | 0.506 ± 0.020 | 0.456 ± 0.116 | 0.565 ± 0.112 | 0.556 ± 0.020 | 0.495 ± 0.069 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58.2 | 76.8 | 45.0 | 68.0 |
| small ResNet, mean pool | 61.6 | 73.4 | 49.2 | 63.8 |
