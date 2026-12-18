# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.520 ± 0.069 | 0.639 ± 0.106 | 0.430 ± 0.109 | 0.460 ± 0.059 | 0.534 ± 0.071 |
| small ResNet + CBAM, mean pool | 0.515 ± 0.051 | 0.576 ± 0.087 | 0.470 ± 0.150 | 0.458 ± 0.038 | 0.505 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 68.4 | 38.6 | 80.4 | 60.6 |
| small ResNet + CBAM, mean pool | 61.6 | 45.4 | 74.8 | 66.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.494 ± 0.035 | 0.390 ± 0.117 | 0.619 ± 0.094 | 0.547 ± 0.041 | 0.449 ± 0.083 |
| small ResNet + CBAM, mean pool | 0.491 ± 0.006 | 0.399 ± 0.049 | 0.602 ± 0.058 | 0.545 ± 0.010 | 0.459 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 52.6 | 82.4 | 43.0 | 70.0 |
| small ResNet + CBAM, mean pool | 53.8 | 81.2 | 45.0 | 68.0 |
