# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.554 ± 0.029 | 0.457 ± 0.044 | 0.645 ± 0.054 | 0.553 ± 0.038 | 0.500 ± 0.034 |
| small ResNet, mean pool | 0.587 ± 0.033 | 0.549 ± 0.110 | 0.623 ± 0.046 | 0.579 ± 0.026 | 0.561 ± 0.069 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 55.8 | 66.2 | 45.4 | 82.6 |
| small ResNet, mean pool | 67.0 | 55.0 | 48.2 | 79.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.593 ± 0.030 | 0.470 ± 0.093 | 0.659 ± 0.062 | 0.428 ± 0.039 | 0.446 ± 0.055 |
| small ResNet, mean pool | 0.614 ± 0.029 | 0.536 ± 0.095 | 0.657 ± 0.077 | 0.461 ± 0.028 | 0.492 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 41.4 | 46.6 | 55.2 | 106.8 |
| small ResNet, mean pool | 47.2 | 40.8 | 55.6 | 106.4 |
