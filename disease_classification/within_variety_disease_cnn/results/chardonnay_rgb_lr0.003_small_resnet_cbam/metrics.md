# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.530 ± 0.032 | 0.354 ± 0.111 | 0.698 ± 0.108 | 0.530 ± 0.060 | 0.417 ± 0.082 |
| small ResNet + CBAM, mean pool | 0.539 ± 0.027 | 0.408 ± 0.099 | 0.664 ± 0.080 | 0.537 ± 0.033 | 0.458 ± 0.074 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 43.2 | 78.8 | 38.6 | 89.4 |
| small ResNet + CBAM, mean pool | 49.8 | 72.2 | 43.0 | 85.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.637 ± 0.018 | 0.432 ± 0.078 | 0.748 ± 0.046 | 0.482 ± 0.028 | 0.453 ± 0.054 |
| small ResNet + CBAM, mean pool | 0.618 ± 0.031 | 0.436 ± 0.069 | 0.716 ± 0.079 | 0.463 ± 0.047 | 0.443 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 38.0 | 50.0 | 40.8 | 121.2 |
| small ResNet + CBAM, mean pool | 38.4 | 49.6 | 46.0 | 116.0 |
