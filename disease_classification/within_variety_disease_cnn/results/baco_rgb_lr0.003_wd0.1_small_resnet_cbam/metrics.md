# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.494 ± 0.073 | 0.484 ± 0.145 | 0.502 ± 0.195 | 0.436 ± 0.074 | 0.446 ± 0.071 |
| small ResNet + CBAM, mean pool | 0.497 ± 0.051 | 0.370 ± 0.167 | 0.593 ± 0.170 | 0.409 ± 0.069 | 0.377 ± 0.089 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 51.8 | 55.2 | 70.2 | 70.8 |
| small ResNet + CBAM, mean pool | 39.6 | 67.4 | 57.4 | 83.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.504 ± 0.020 | 0.464 ± 0.152 | 0.552 ± 0.138 | 0.552 ± 0.006 | 0.494 ± 0.089 |
| small ResNet + CBAM, mean pool | 0.508 ± 0.009 | 0.458 ± 0.081 | 0.568 ± 0.087 | 0.560 ± 0.012 | 0.500 ± 0.046 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 62.6 | 72.4 | 50.6 | 62.4 |
| small ResNet + CBAM, mean pool | 61.8 | 73.2 | 48.8 | 64.2 |
