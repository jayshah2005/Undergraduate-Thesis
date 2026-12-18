# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.546 ± 0.037 | 0.436 ± 0.070 | 0.650 ± 0.083 | 0.546 ± 0.048 | 0.482 ± 0.050 |
| small ResNet, mean pool | 0.563 ± 0.023 | 0.498 ± 0.047 | 0.625 ± 0.083 | 0.563 ± 0.036 | 0.526 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 53.2 | 68.8 | 44.8 | 83.2 |
| small ResNet, mean pool | 60.8 | 61.2 | 48.0 | 80.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.622 ± 0.021 | 0.480 ± 0.063 | 0.699 ± 0.043 | 0.464 ± 0.026 | 0.470 ± 0.038 |
| small ResNet, mean pool | 0.594 ± 0.025 | 0.475 ± 0.133 | 0.659 ± 0.091 | 0.430 ± 0.025 | 0.444 ± 0.079 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 42.2 | 45.8 | 48.8 | 113.2 |
| small ResNet, mean pool | 41.8 | 46.2 | 55.2 | 106.8 |
