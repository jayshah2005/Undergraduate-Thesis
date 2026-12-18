# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.494 ± 0.041 | 0.400 ± 0.207 | 0.565 ± 0.193 | 0.411 ± 0.058 | 0.387 ± 0.103 |
| small ResNet + ECA, mean pool | 0.537 ± 0.036 | 0.282 ± 0.132 | 0.730 ± 0.149 | 0.452 ± 0.050 | 0.332 ± 0.085 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 42.8 | 64.2 | 61.4 | 79.6 |
| small ResNet + ECA, mean pool | 30.2 | 76.8 | 38.0 | 103.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.525 ± 0.013 | 0.456 ± 0.050 | 0.607 ± 0.082 | 0.584 ± 0.028 | 0.510 ± 0.025 |
| small ResNet + ECA, mean pool | 0.523 ± 0.027 | 0.450 ± 0.133 | 0.611 ± 0.119 | 0.581 ± 0.029 | 0.499 ± 0.082 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 61.6 | 73.4 | 44.4 | 68.6 |
| small ResNet + ECA, mean pool | 60.8 | 74.2 | 44.0 | 69.0 |
