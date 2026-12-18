# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.504 ± 0.052 | 0.260 ± 0.152 | 0.689 ± 0.140 | 0.381 ± 0.118 | 0.293 ± 0.141 |
| small ResNet + CBAM, mean pool | 0.485 ± 0.038 | 0.484 ± 0.257 | 0.485 ± 0.170 | 0.387 ± 0.108 | 0.418 ± 0.176 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 27.8 | 79.2 | 43.8 | 97.2 |
| small ResNet + CBAM, mean pool | 51.8 | 55.2 | 72.6 | 68.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.510 ± 0.045 | 0.385 ± 0.106 | 0.660 ± 0.055 | 0.570 ± 0.044 | 0.456 ± 0.087 |
| small ResNet + CBAM, mean pool | 0.515 ± 0.010 | 0.390 ± 0.102 | 0.665 ± 0.118 | 0.586 ± 0.024 | 0.461 ± 0.064 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 52.0 | 83.0 | 38.4 | 74.6 |
| small ResNet + CBAM, mean pool | 52.6 | 82.4 | 37.8 | 75.2 |
