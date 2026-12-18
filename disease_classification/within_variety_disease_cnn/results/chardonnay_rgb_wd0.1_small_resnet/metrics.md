# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.542 ± 0.034 | 0.451 ± 0.058 | 0.628 ± 0.074 | 0.539 ± 0.048 | 0.489 ± 0.041 |
| small ResNet, mean pool | 0.570 ± 0.021 | 0.489 ± 0.028 | 0.647 ± 0.061 | 0.571 ± 0.034 | 0.525 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 55.0 | 67.0 | 47.6 | 80.4 |
| small ResNet, mean pool | 59.6 | 62.4 | 45.2 | 82.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.618 ± 0.018 | 0.468 ± 0.050 | 0.699 ± 0.032 | 0.458 ± 0.024 | 0.462 ± 0.032 |
| small ResNet, mean pool | 0.582 ± 0.071 | 0.477 ± 0.095 | 0.638 ± 0.148 | 0.428 ± 0.051 | 0.444 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 41.2 | 46.8 | 48.8 | 113.2 |
| small ResNet, mean pool | 42.0 | 46.0 | 58.6 | 103.4 |
