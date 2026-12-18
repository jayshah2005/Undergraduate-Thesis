# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.542 ± 0.031 | 0.439 ± 0.066 | 0.641 ± 0.080 | 0.540 ± 0.038 | 0.482 ± 0.044 |
| small ResNet, mean pool | 0.579 ± 0.019 | 0.477 ± 0.047 | 0.677 ± 0.079 | 0.588 ± 0.034 | 0.525 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 53.6 | 68.4 | 46.0 | 82.0 |
| small ResNet, mean pool | 58.2 | 63.8 | 41.4 | 86.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.603 ± 0.026 | 0.486 ± 0.042 | 0.667 ± 0.048 | 0.444 ± 0.028 | 0.463 ± 0.025 |
| small ResNet, mean pool | 0.612 ± 0.027 | 0.482 ± 0.112 | 0.683 ± 0.076 | 0.451 ± 0.031 | 0.461 ± 0.067 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 42.8 | 45.2 | 54.0 | 108.0 |
| small ResNet, mean pool | 42.4 | 45.6 | 51.4 | 110.6 |
