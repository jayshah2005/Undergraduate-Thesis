# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.539 ± 0.022 | 0.474 ± 0.152 | 0.602 ± 0.113 | 0.527 ± 0.030 | 0.490 ± 0.102 |
| small ResNet + CBAM, mean pool | 0.555 ± 0.019 | 0.526 ± 0.041 | 0.583 ± 0.064 | 0.548 ± 0.023 | 0.535 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 57.8 | 64.2 | 51.0 | 77.0 |
| small ResNet + CBAM, mean pool | 64.2 | 57.8 | 53.4 | 74.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.596 ± 0.065 | 0.407 ± 0.126 | 0.699 ± 0.156 | 0.438 ± 0.055 | 0.408 ± 0.060 |
| small ResNet + CBAM, mean pool | 0.581 ± 0.045 | 0.418 ± 0.061 | 0.669 ± 0.095 | 0.413 ± 0.044 | 0.412 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 35.8 | 52.2 | 48.8 | 113.2 |
| small ResNet + CBAM, mean pool | 36.8 | 51.2 | 53.6 | 108.4 |
