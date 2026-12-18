# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.564 ± 0.025 | 0.544 ± 0.069 | 0.583 ± 0.082 | 0.556 ± 0.026 | 0.548 ± 0.035 |
| small ResNet + CBAM, mean pool | 0.538 ± 0.032 | 0.574 ± 0.034 | 0.503 ± 0.090 | 0.527 ± 0.034 | 0.548 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 66.4 | 55.6 | 53.4 | 74.6 |
| small ResNet + CBAM, mean pool | 70.0 | 52.0 | 63.6 | 64.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.577 ± 0.035 | 0.489 ± 0.068 | 0.625 ± 0.082 | 0.418 ± 0.033 | 0.447 ± 0.026 |
| small ResNet + CBAM, mean pool | 0.563 ± 0.072 | 0.468 ± 0.086 | 0.615 ± 0.137 | 0.409 ± 0.065 | 0.430 ± 0.046 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 43.0 | 45.0 | 60.8 | 101.2 |
| small ResNet + CBAM, mean pool | 41.2 | 46.8 | 62.4 | 99.6 |
