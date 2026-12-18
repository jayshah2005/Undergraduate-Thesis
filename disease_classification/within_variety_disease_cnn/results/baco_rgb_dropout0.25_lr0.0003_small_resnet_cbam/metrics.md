# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.490 ± 0.037 | 0.351 ± 0.176 | 0.596 ± 0.153 | 0.377 ± 0.106 | 0.353 ± 0.143 |
| small ResNet + CBAM, mean pool | 0.534 ± 0.040 | 0.307 ± 0.061 | 0.706 ± 0.088 | 0.446 ± 0.061 | 0.360 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 37.6 | 69.4 | 57.0 | 84.0 |
| small ResNet + CBAM, mean pool | 32.8 | 74.2 | 41.4 | 99.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.517 ± 0.008 | 0.418 ± 0.081 | 0.635 ± 0.104 | 0.581 ± 0.020 | 0.482 ± 0.045 |
| small ResNet + CBAM, mean pool | 0.544 ± 0.023 | 0.464 ± 0.053 | 0.641 ± 0.087 | 0.610 ± 0.036 | 0.525 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 56.4 | 78.6 | 41.2 | 71.8 |
| small ResNet + CBAM, mean pool | 62.6 | 72.4 | 40.6 | 72.4 |
