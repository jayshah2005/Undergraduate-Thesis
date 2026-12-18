# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.537 ± 0.036 | 0.390 ± 0.082 | 0.677 ± 0.073 | 0.535 ± 0.046 | 0.448 ± 0.066 |
| small ResNet + CBAM, mean pool | 0.563 ± 0.034 | 0.475 ± 0.101 | 0.647 ± 0.034 | 0.558 ± 0.037 | 0.511 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 47.6 | 74.4 | 41.4 | 86.6 |
| small ResNet + CBAM, mean pool | 58.0 | 64.0 | 45.2 | 82.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.637 ± 0.017 | 0.452 ± 0.060 | 0.737 ± 0.054 | 0.486 ± 0.024 | 0.466 ± 0.028 |
| small ResNet + CBAM, mean pool | 0.611 ± 0.009 | 0.386 ± 0.082 | 0.733 ± 0.052 | 0.440 ± 0.012 | 0.408 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 39.8 | 48.2 | 42.6 | 119.4 |
| small ResNet + CBAM, mean pool | 34.0 | 54.0 | 43.2 | 118.8 |
