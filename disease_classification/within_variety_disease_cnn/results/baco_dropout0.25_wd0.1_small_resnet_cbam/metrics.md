# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.510 ± 0.067 | 0.658 ± 0.103 | 0.399 ± 0.146 | 0.458 ± 0.051 | 0.536 ± 0.051 |
| small ResNet + CBAM, mean pool | 0.550 ± 0.058 | 0.566 ± 0.102 | 0.538 ± 0.115 | 0.485 ± 0.049 | 0.519 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 70.4 | 36.6 | 84.8 | 56.2 |
| small ResNet + CBAM, mean pool | 60.6 | 46.4 | 65.2 | 75.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.502 ± 0.026 | 0.470 ± 0.108 | 0.540 ± 0.090 | 0.548 ± 0.020 | 0.501 ± 0.070 |
| small ResNet + CBAM, mean pool | 0.472 ± 0.018 | 0.323 ± 0.083 | 0.650 ± 0.097 | 0.524 ± 0.029 | 0.395 ± 0.060 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 63.4 | 71.6 | 52.0 | 61.0 |
| small ResNet + CBAM, mean pool | 43.6 | 91.4 | 39.6 | 73.4 |
