# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.546 ± 0.027 | 0.449 ± 0.056 | 0.639 ± 0.094 | 0.548 ± 0.042 | 0.490 ± 0.026 |
| small ResNet, mean pool | 0.579 ± 0.017 | 0.515 ± 0.118 | 0.641 ± 0.094 | 0.579 ± 0.020 | 0.538 ± 0.066 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 54.8 | 67.2 | 46.2 | 81.8 |
| small ResNet, mean pool | 62.8 | 59.2 | 46.0 | 82.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.612 ± 0.023 | 0.459 ± 0.061 | 0.695 ± 0.066 | 0.453 ± 0.027 | 0.453 ± 0.022 |
| small ResNet, mean pool | 0.626 ± 0.023 | 0.384 ± 0.076 | 0.757 ± 0.049 | 0.463 ± 0.038 | 0.417 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 40.4 | 47.6 | 49.4 | 112.6 |
| small ResNet, mean pool | 33.8 | 54.2 | 39.4 | 122.6 |
