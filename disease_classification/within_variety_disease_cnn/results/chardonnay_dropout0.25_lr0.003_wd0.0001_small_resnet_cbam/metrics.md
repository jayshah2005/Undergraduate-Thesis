# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.543 ± 0.048 | 0.552 ± 0.082 | 0.534 ± 0.059 | 0.530 ± 0.050 | 0.540 ± 0.061 |
| small ResNet + CBAM, mean pool | 0.537 ± 0.018 | 0.554 ± 0.050 | 0.520 ± 0.068 | 0.525 ± 0.019 | 0.538 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 67.4 | 54.6 | 59.6 | 68.4 |
| small ResNet + CBAM, mean pool | 67.6 | 54.4 | 61.4 | 66.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.556 ± 0.031 | 0.461 ± 0.058 | 0.607 ± 0.053 | 0.390 ± 0.033 | 0.422 ± 0.038 |
| small ResNet + CBAM, mean pool | 0.602 ± 0.042 | 0.416 ± 0.049 | 0.702 ± 0.085 | 0.440 ± 0.056 | 0.423 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 40.6 | 47.4 | 63.6 | 98.4 |
| small ResNet + CBAM, mean pool | 36.6 | 51.4 | 48.2 | 113.8 |
