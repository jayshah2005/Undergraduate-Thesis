# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.514 ± 0.055 | 0.622 ± 0.146 | 0.431 ± 0.127 | 0.454 ± 0.047 | 0.520 ± 0.070 |
| small ResNet + CBAM, mean pool | 0.528 ± 0.045 | 0.585 ± 0.134 | 0.485 ± 0.171 | 0.469 ± 0.033 | 0.513 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 66.6 | 40.4 | 80.2 | 60.8 |
| small ResNet + CBAM, mean pool | 62.6 | 44.4 | 72.6 | 68.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.486 ± 0.017 | 0.413 ± 0.155 | 0.573 ± 0.166 | 0.538 ± 0.023 | 0.455 ± 0.095 |
| small ResNet + CBAM, mean pool | 0.488 ± 0.022 | 0.361 ± 0.096 | 0.639 ± 0.097 | 0.544 ± 0.037 | 0.429 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 55.8 | 79.2 | 48.2 | 64.8 |
| small ResNet + CBAM, mean pool | 48.8 | 86.2 | 40.8 | 72.2 |
