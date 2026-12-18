# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.551 ± 0.031 | 0.500 ± 0.061 | 0.600 ± 0.076 | 0.546 ± 0.041 | 0.520 ± 0.039 |
| small ResNet + ECA, mean pool | 0.566 ± 0.031 | 0.482 ± 0.044 | 0.645 ± 0.053 | 0.565 ± 0.038 | 0.519 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 61.0 | 61.0 | 51.2 | 76.8 |
| small ResNet + ECA, mean pool | 58.8 | 63.2 | 45.4 | 82.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.618 ± 0.012 | 0.414 ± 0.136 | 0.728 ± 0.064 | 0.446 ± 0.032 | 0.423 ± 0.092 |
| small ResNet + ECA, mean pool | 0.615 ± 0.038 | 0.525 ± 0.108 | 0.664 ± 0.113 | 0.465 ± 0.031 | 0.487 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 36.4 | 51.6 | 44.0 | 118.0 |
| small ResNet + ECA, mean pool | 46.2 | 41.8 | 54.4 | 107.6 |
