# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.569 ± 0.023 | 0.469 ± 0.055 | 0.664 ± 0.035 | 0.570 ± 0.028 | 0.514 ± 0.041 |
| small ResNet + ECA, mean pool | 0.547 ± 0.032 | 0.457 ± 0.056 | 0.633 ± 0.101 | 0.549 ± 0.047 | 0.495 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 57.2 | 64.8 | 43.0 | 85.0 |
| small ResNet + ECA, mean pool | 55.8 | 66.2 | 47.0 | 81.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.627 ± 0.020 | 0.525 ± 0.061 | 0.683 ± 0.048 | 0.474 ± 0.024 | 0.497 ± 0.031 |
| small ResNet + ECA, mean pool | 0.600 ± 0.043 | 0.514 ± 0.072 | 0.647 ± 0.093 | 0.446 ± 0.038 | 0.474 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 46.2 | 41.8 | 51.4 | 110.6 |
| small ResNet + ECA, mean pool | 45.2 | 42.8 | 57.2 | 104.8 |
