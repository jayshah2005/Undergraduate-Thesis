# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.532 ± 0.051 | 0.585 ± 0.189 | 0.492 ± 0.193 | 0.472 ± 0.047 | 0.509 ± 0.080 |
| small ResNet + ECA, mean pool | 0.524 ± 0.041 | 0.501 ± 0.178 | 0.542 ± 0.169 | 0.457 ± 0.054 | 0.465 ± 0.085 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 62.6 | 44.4 | 71.6 | 69.4 |
| small ResNet + ECA, mean pool | 53.6 | 53.4 | 64.6 | 76.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.520 ± 0.017 | 0.529 ± 0.081 | 0.510 ± 0.081 | 0.564 ± 0.015 | 0.543 ± 0.044 |
| small ResNet + ECA, mean pool | 0.511 ± 0.025 | 0.419 ± 0.110 | 0.621 ± 0.107 | 0.570 ± 0.029 | 0.477 ± 0.071 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 71.4 | 63.6 | 55.4 | 57.6 |
| small ResNet + ECA, mean pool | 56.6 | 78.4 | 42.8 | 70.2 |
