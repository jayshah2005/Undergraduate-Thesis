# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.553 ± 0.026 | 0.449 ± 0.026 | 0.652 ± 0.046 | 0.553 ± 0.034 | 0.495 ± 0.024 |
| small ResNet, mean pool | 0.566 ± 0.012 | 0.508 ± 0.071 | 0.620 ± 0.071 | 0.562 ± 0.016 | 0.531 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 54.8 | 67.2 | 44.6 | 83.4 |
| small ResNet, mean pool | 62.0 | 60.0 | 48.6 | 79.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.625 ± 0.025 | 0.468 ± 0.115 | 0.710 ± 0.088 | 0.470 ± 0.027 | 0.462 ± 0.061 |
| small ResNet, mean pool | 0.614 ± 0.026 | 0.525 ± 0.083 | 0.662 ± 0.066 | 0.459 ± 0.026 | 0.487 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 41.2 | 46.8 | 47.0 | 115.0 |
| small ResNet, mean pool | 46.2 | 41.8 | 54.8 | 107.2 |
