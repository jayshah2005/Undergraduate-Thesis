# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.572 ± 0.041 | 0.500 ± 0.103 | 0.641 ± 0.063 | 0.568 ± 0.045 | 0.529 ± 0.077 |
| small ResNet, mean pool | 0.567 ± 0.031 | 0.492 ± 0.033 | 0.639 ± 0.091 | 0.570 ± 0.046 | 0.526 ± 0.007 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 61.0 | 61.0 | 46.0 | 82.0 |
| small ResNet, mean pool | 60.0 | 62.0 | 46.2 | 81.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.571 ± 0.055 | 0.484 ± 0.121 | 0.619 ± 0.137 | 0.414 ± 0.046 | 0.439 ± 0.051 |
| small ResNet, mean pool | 0.565 ± 0.066 | 0.520 ± 0.143 | 0.589 ± 0.143 | 0.411 ± 0.056 | 0.452 ± 0.077 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 42.6 | 45.4 | 61.8 | 100.2 |
| small ResNet, mean pool | 45.8 | 42.2 | 66.6 | 95.4 |
