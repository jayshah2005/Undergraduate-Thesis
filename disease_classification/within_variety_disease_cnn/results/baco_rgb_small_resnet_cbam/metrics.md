# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.477 ± 0.053 | 0.454 ± 0.240 | 0.494 ± 0.213 | 0.400 ± 0.069 | 0.405 ± 0.130 |
| small ResNet + CBAM, mean pool | 0.507 ± 0.016 | 0.342 ± 0.179 | 0.633 ± 0.144 | 0.403 ± 0.049 | 0.358 ± 0.112 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 48.6 | 58.4 | 71.4 | 69.6 |
| small ResNet + CBAM, mean pool | 36.6 | 70.4 | 51.8 | 89.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.502 ± 0.012 | 0.415 ± 0.076 | 0.605 ± 0.085 | 0.558 ± 0.016 | 0.472 ± 0.049 |
| small ResNet + CBAM, mean pool | 0.514 ± 0.026 | 0.427 ± 0.098 | 0.618 ± 0.103 | 0.573 ± 0.033 | 0.484 ± 0.063 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 56.0 | 79.0 | 44.6 | 68.4 |
| small ResNet + CBAM, mean pool | 57.6 | 77.4 | 43.2 | 69.8 |
