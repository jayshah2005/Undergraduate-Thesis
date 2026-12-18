# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.480 ± 0.063 | 0.355 ± 0.161 | 0.574 ± 0.172 | 0.389 ± 0.108 | 0.359 ± 0.110 |
| small ResNet + CBAM, mean pool | 0.553 ± 0.042 | 0.299 ± 0.065 | 0.746 ± 0.105 | 0.482 ± 0.056 | 0.363 ± 0.049 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 38.0 | 69.0 | 60.0 | 81.0 |
| small ResNet + CBAM, mean pool | 32.0 | 75.0 | 35.8 | 105.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.523 ± 0.016 | 0.492 ± 0.053 | 0.561 ± 0.091 | 0.575 ± 0.028 | 0.528 ± 0.022 |
| small ResNet + CBAM, mean pool | 0.527 ± 0.017 | 0.456 ± 0.072 | 0.612 ± 0.120 | 0.591 ± 0.039 | 0.510 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 66.4 | 68.6 | 49.6 | 63.4 |
| small ResNet + CBAM, mean pool | 61.6 | 73.4 | 43.8 | 69.2 |
