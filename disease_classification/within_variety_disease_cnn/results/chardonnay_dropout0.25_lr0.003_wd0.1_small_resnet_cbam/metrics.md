# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.533 ± 0.027 | 0.564 ± 0.063 | 0.503 ± 0.086 | 0.522 ± 0.029 | 0.540 ± 0.028 |
| small ResNet + CBAM, mean pool | 0.553 ± 0.015 | 0.551 ± 0.065 | 0.555 ± 0.089 | 0.544 ± 0.023 | 0.544 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 68.8 | 53.2 | 63.6 | 64.4 |
| small ResNet + CBAM, mean pool | 67.2 | 54.8 | 57.0 | 71.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.554 ± 0.042 | 0.455 ± 0.053 | 0.609 ± 0.081 | 0.390 ± 0.038 | 0.418 ± 0.030 |
| small ResNet + CBAM, mean pool | 0.610 ± 0.036 | 0.432 ± 0.061 | 0.706 ± 0.068 | 0.448 ± 0.047 | 0.437 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 40.0 | 48.0 | 63.4 | 98.6 |
| small ResNet + CBAM, mean pool | 38.0 | 50.0 | 47.6 | 114.4 |
