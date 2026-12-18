# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.513 ± 0.073 | 0.492 ± 0.138 | 0.529 ± 0.123 | 0.440 ± 0.084 | 0.460 ± 0.104 |
| small ResNet + CBAM, mean pool | 0.522 ± 0.065 | 0.267 ± 0.112 | 0.715 ± 0.133 | 0.419 ± 0.087 | 0.317 ± 0.105 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 52.6 | 54.4 | 66.4 | 74.6 |
| small ResNet + CBAM, mean pool | 28.6 | 78.4 | 40.2 | 100.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.515 ± 0.011 | 0.481 ± 0.137 | 0.554 ± 0.142 | 0.565 ± 0.009 | 0.511 ± 0.075 |
| small ResNet + CBAM, mean pool | 0.506 ± 0.016 | 0.418 ± 0.096 | 0.612 ± 0.098 | 0.564 ± 0.018 | 0.475 ± 0.059 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 65.0 | 70.0 | 50.4 | 62.6 |
| small ResNet + CBAM, mean pool | 56.4 | 78.6 | 43.8 | 69.2 |
