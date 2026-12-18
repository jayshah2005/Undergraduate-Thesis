# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.534 ± 0.037 | 0.451 ± 0.103 | 0.614 ± 0.093 | 0.528 ± 0.047 | 0.482 ± 0.065 |
| small ResNet, mean pool | 0.553 ± 0.014 | 0.502 ± 0.083 | 0.602 ± 0.078 | 0.547 ± 0.021 | 0.520 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 55.0 | 67.0 | 49.4 | 78.6 |
| small ResNet, mean pool | 61.2 | 60.8 | 51.0 | 77.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.614 ± 0.042 | 0.520 ± 0.106 | 0.664 ± 0.116 | 0.465 ± 0.038 | 0.484 ± 0.034 |
| small ResNet, mean pool | 0.631 ± 0.016 | 0.452 ± 0.078 | 0.728 ± 0.059 | 0.477 ± 0.021 | 0.461 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 45.8 | 42.2 | 54.4 | 107.6 |
| small ResNet, mean pool | 39.8 | 48.2 | 44.0 | 118.0 |
