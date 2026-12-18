# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.503 ± 0.078 | 0.469 ± 0.225 | 0.529 ± 0.117 | 0.402 ± 0.145 | 0.428 ± 0.185 |
| small ResNet + CBAM, mean pool | 0.544 ± 0.030 | 0.252 ± 0.141 | 0.765 ± 0.086 | 0.430 ± 0.071 | 0.307 ± 0.130 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 50.2 | 56.8 | 66.4 | 74.6 |
| small ResNet + CBAM, mean pool | 27.0 | 80.0 | 33.2 | 107.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.513 ± 0.022 | 0.477 ± 0.144 | 0.556 ± 0.126 | 0.561 ± 0.008 | 0.506 ± 0.092 |
| small ResNet + CBAM, mean pool | 0.501 ± 0.029 | 0.401 ± 0.083 | 0.619 ± 0.094 | 0.559 ± 0.038 | 0.463 ± 0.056 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 64.4 | 70.6 | 50.2 | 62.8 |
| small ResNet + CBAM, mean pool | 54.2 | 80.8 | 43.0 | 70.0 |
