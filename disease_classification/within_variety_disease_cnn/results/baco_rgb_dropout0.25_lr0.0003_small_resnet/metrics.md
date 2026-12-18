# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.520 ± 0.043 | 0.321 ± 0.163 | 0.671 ± 0.164 | 0.433 ± 0.057 | 0.347 ± 0.120 |
| small ResNet, mean pool | 0.553 ± 0.047 | 0.288 ± 0.188 | 0.755 ± 0.208 | 0.516 ± 0.104 | 0.326 ± 0.149 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 34.4 | 72.6 | 46.4 | 94.6 |
| small ResNet, mean pool | 30.8 | 76.2 | 34.6 | 106.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.540 ± 0.018 | 0.508 ± 0.039 | 0.577 ± 0.038 | 0.589 ± 0.019 | 0.545 ± 0.027 |
| small ResNet, mean pool | 0.530 ± 0.016 | 0.536 ± 0.130 | 0.522 ± 0.125 | 0.574 ± 0.009 | 0.547 ± 0.074 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 68.6 | 66.4 | 47.8 | 65.2 |
| small ResNet, mean pool | 72.4 | 62.6 | 54.0 | 59.0 |
