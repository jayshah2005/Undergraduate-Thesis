# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.507 ± 0.070 | 0.557 ± 0.222 | 0.470 ± 0.150 | 0.435 ± 0.082 | 0.480 ± 0.126 |
| small ResNet + CBAM, mean pool | 0.469 ± 0.055 | 0.516 ± 0.180 | 0.433 ± 0.168 | 0.407 ± 0.056 | 0.447 ± 0.083 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 59.6 | 47.4 | 74.8 | 66.2 |
| small ResNet + CBAM, mean pool | 55.2 | 51.8 | 80.0 | 61.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.488 ± 0.035 | 0.387 ± 0.182 | 0.609 ± 0.163 | 0.526 ± 0.068 | 0.429 ± 0.158 |
| small ResNet + CBAM, mean pool | 0.480 ± 0.021 | 0.298 ± 0.084 | 0.697 ± 0.096 | 0.543 ± 0.031 | 0.378 ± 0.074 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 52.2 | 82.8 | 44.2 | 68.8 |
| small ResNet + CBAM, mean pool | 40.2 | 94.8 | 34.2 | 78.8 |
