# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.560 ± 0.041 | 0.505 ± 0.191 | 0.601 ± 0.152 | 0.492 ± 0.055 | 0.484 ± 0.098 |
| small ResNet, mean pool | 0.535 ± 0.024 | 0.576 ± 0.170 | 0.504 ± 0.139 | 0.466 ± 0.030 | 0.506 ± 0.087 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 54.0 | 53.0 | 56.2 | 84.8 |
| small ResNet, mean pool | 61.6 | 45.4 | 70.0 | 71.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.538 ± 0.023 | 0.418 ± 0.085 | 0.681 ± 0.109 | 0.616 ± 0.043 | 0.492 ± 0.054 |
| small ResNet, mean pool | 0.521 ± 0.027 | 0.422 ± 0.047 | 0.639 ± 0.111 | 0.589 ± 0.045 | 0.489 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 56.4 | 78.6 | 36.0 | 77.0 |
| small ResNet, mean pool | 57.0 | 78.0 | 40.8 | 72.2 |
