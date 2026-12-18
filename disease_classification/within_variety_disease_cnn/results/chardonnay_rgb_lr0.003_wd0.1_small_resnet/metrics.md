# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.550 ± 0.021 | 0.425 ± 0.123 | 0.669 ± 0.106 | 0.551 ± 0.026 | 0.472 ± 0.077 |
| small ResNet, mean pool | 0.566 ± 0.020 | 0.531 ± 0.092 | 0.598 ± 0.065 | 0.557 ± 0.016 | 0.541 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 51.8 | 70.2 | 42.4 | 85.6 |
| small ResNet, mean pool | 64.8 | 57.2 | 51.4 | 76.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.615 ± 0.039 | 0.514 ± 0.099 | 0.670 ± 0.104 | 0.465 ± 0.040 | 0.482 ± 0.038 |
| small ResNet, mean pool | 0.650 ± 0.016 | 0.466 ± 0.077 | 0.749 ± 0.045 | 0.503 ± 0.024 | 0.481 ± 0.046 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 45.2 | 42.8 | 53.4 | 108.6 |
| small ResNet, mean pool | 41.0 | 47.0 | 40.6 | 121.4 |
