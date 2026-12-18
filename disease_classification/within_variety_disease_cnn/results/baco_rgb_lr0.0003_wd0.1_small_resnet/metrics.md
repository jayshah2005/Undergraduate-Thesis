# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.489 ± 0.038 | 0.426 ± 0.204 | 0.536 ± 0.178 | 0.404 ± 0.036 | 0.399 ± 0.116 |
| small ResNet, mean pool | 0.515 ± 0.045 | 0.400 ± 0.253 | 0.601 ± 0.251 | 0.439 ± 0.041 | 0.379 ± 0.154 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 45.6 | 61.4 | 65.4 | 75.6 |
| small ResNet, mean pool | 42.8 | 64.2 | 56.2 | 84.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.515 ± 0.019 | 0.473 ± 0.132 | 0.565 ± 0.139 | 0.567 ± 0.024 | 0.507 ± 0.075 |
| small ResNet, mean pool | 0.534 ± 0.034 | 0.502 ± 0.140 | 0.572 ± 0.137 | 0.585 ± 0.038 | 0.532 ± 0.082 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 63.8 | 71.2 | 49.2 | 63.8 |
| small ResNet, mean pool | 67.8 | 67.2 | 48.4 | 64.6 |
