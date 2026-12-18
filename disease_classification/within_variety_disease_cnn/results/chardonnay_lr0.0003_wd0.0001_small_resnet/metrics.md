# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.565 ± 0.023 | 0.489 ± 0.099 | 0.637 ± 0.082 | 0.563 ± 0.025 | 0.519 ± 0.056 |
| small ResNet, mean pool | 0.566 ± 0.017 | 0.607 ± 0.035 | 0.527 ± 0.041 | 0.550 ± 0.017 | 0.577 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 59.6 | 62.4 | 46.4 | 81.6 |
| small ResNet, mean pool | 74.0 | 48.0 | 60.6 | 67.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.598 ± 0.056 | 0.386 ± 0.088 | 0.712 ± 0.123 | 0.437 ± 0.070 | 0.401 ± 0.039 |
| small ResNet, mean pool | 0.598 ± 0.018 | 0.352 ± 0.094 | 0.731 ± 0.066 | 0.415 ± 0.025 | 0.376 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 34.0 | 54.0 | 46.6 | 115.4 |
| small ResNet, mean pool | 31.0 | 57.0 | 43.6 | 118.4 |
