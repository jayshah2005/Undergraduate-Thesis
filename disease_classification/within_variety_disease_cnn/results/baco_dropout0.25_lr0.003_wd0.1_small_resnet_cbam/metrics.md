# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.527 ± 0.061 | 0.660 ± 0.126 | 0.426 ± 0.200 | 0.474 ± 0.040 | 0.544 ± 0.020 |
| small ResNet + CBAM, mean pool | 0.524 ± 0.048 | 0.656 ± 0.111 | 0.424 ± 0.160 | 0.469 ± 0.039 | 0.542 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 70.6 | 36.4 | 81.0 | 60.0 |
| small ResNet + CBAM, mean pool | 70.2 | 36.8 | 81.2 | 59.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.499 ± 0.017 | 0.394 ± 0.167 | 0.625 ± 0.164 | 0.558 ± 0.010 | 0.445 ± 0.118 |
| small ResNet + CBAM, mean pool | 0.494 ± 0.034 | 0.421 ± 0.126 | 0.582 ± 0.147 | 0.550 ± 0.050 | 0.468 ± 0.078 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 53.2 | 81.8 | 42.4 | 70.6 |
| small ResNet + CBAM, mean pool | 56.8 | 78.2 | 47.2 | 65.8 |
