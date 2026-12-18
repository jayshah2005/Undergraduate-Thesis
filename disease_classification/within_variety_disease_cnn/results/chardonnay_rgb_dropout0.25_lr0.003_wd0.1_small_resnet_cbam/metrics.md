# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.525 ± 0.024 | 0.395 ± 0.062 | 0.648 ± 0.062 | 0.518 ± 0.033 | 0.446 ± 0.042 |
| small ResNet + CBAM, mean pool | 0.547 ± 0.028 | 0.415 ± 0.037 | 0.673 ± 0.070 | 0.551 ± 0.043 | 0.472 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 48.2 | 73.8 | 45.0 | 83.0 |
| small ResNet + CBAM, mean pool | 50.6 | 71.4 | 41.8 | 86.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.626 ± 0.015 | 0.498 ± 0.069 | 0.695 ± 0.053 | 0.471 ± 0.017 | 0.482 ± 0.029 |
| small ResNet + CBAM, mean pool | 0.630 ± 0.028 | 0.389 ± 0.060 | 0.762 ± 0.021 | 0.468 ± 0.051 | 0.424 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 43.8 | 44.2 | 49.4 | 112.6 |
| small ResNet + CBAM, mean pool | 34.2 | 53.8 | 38.6 | 123.4 |
