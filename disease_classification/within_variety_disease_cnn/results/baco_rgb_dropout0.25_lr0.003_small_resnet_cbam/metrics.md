# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.519 ± 0.067 | 0.516 ± 0.122 | 0.521 ± 0.132 | 0.454 ± 0.059 | 0.477 ± 0.070 |
| small ResNet + CBAM, mean pool | 0.506 ± 0.065 | 0.376 ± 0.188 | 0.604 ± 0.190 | 0.417 ± 0.074 | 0.376 ± 0.136 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 55.2 | 51.8 | 67.6 | 73.4 |
| small ResNet + CBAM, mean pool | 40.2 | 66.8 | 55.8 | 85.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.516 ± 0.022 | 0.452 ± 0.094 | 0.593 ± 0.110 | 0.572 ± 0.032 | 0.500 ± 0.056 |
| small ResNet + CBAM, mean pool | 0.504 ± 0.019 | 0.470 ± 0.157 | 0.545 ± 0.149 | 0.551 ± 0.007 | 0.496 ± 0.098 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 61.0 | 74.0 | 46.0 | 67.0 |
| small ResNet + CBAM, mean pool | 63.4 | 71.6 | 51.4 | 61.6 |
