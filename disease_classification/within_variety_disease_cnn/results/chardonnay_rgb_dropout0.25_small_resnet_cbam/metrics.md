# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.557 ± 0.015 | 0.390 ± 0.067 | 0.716 ± 0.059 | 0.568 ± 0.023 | 0.459 ± 0.049 |
| small ResNet + CBAM, mean pool | 0.551 ± 0.029 | 0.469 ± 0.104 | 0.630 ± 0.080 | 0.547 ± 0.034 | 0.500 ± 0.069 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 47.6 | 74.4 | 36.4 | 91.6 |
| small ResNet + CBAM, mean pool | 57.2 | 64.8 | 47.4 | 80.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.596 ± 0.017 | 0.455 ± 0.111 | 0.673 ± 0.054 | 0.427 ± 0.031 | 0.437 ± 0.064 |
| small ResNet + CBAM, mean pool | 0.611 ± 0.011 | 0.443 ± 0.112 | 0.702 ± 0.069 | 0.446 ± 0.017 | 0.439 ± 0.064 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 40.0 | 48.0 | 53.0 | 109.0 |
| small ResNet + CBAM, mean pool | 39.0 | 49.0 | 48.2 | 113.8 |
