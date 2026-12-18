# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.580 ± 0.027 | 0.534 ± 0.048 | 0.623 ± 0.066 | 0.577 ± 0.033 | 0.553 ± 0.027 |
| small ResNet, mean pool | 0.569 ± 0.014 | 0.474 ± 0.028 | 0.659 ± 0.052 | 0.572 ± 0.023 | 0.517 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 65.2 | 56.8 | 48.2 | 79.8 |
| small ResNet, mean pool | 57.8 | 64.2 | 43.6 | 84.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.563 ± 0.055 | 0.500 ± 0.083 | 0.598 ± 0.127 | 0.410 ± 0.038 | 0.445 ± 0.019 |
| small ResNet, mean pool | 0.571 ± 0.067 | 0.509 ± 0.140 | 0.605 ± 0.152 | 0.418 ± 0.058 | 0.450 ± 0.074 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 44.0 | 44.0 | 65.2 | 96.8 |
| small ResNet, mean pool | 44.8 | 43.2 | 64.0 | 98.0 |
