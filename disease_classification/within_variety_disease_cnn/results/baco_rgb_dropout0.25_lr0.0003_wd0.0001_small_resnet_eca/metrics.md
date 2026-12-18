# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.497 ± 0.043 | 0.404 ± 0.201 | 0.567 ± 0.196 | 0.418 ± 0.058 | 0.392 ± 0.098 |
| small ResNet + ECA, mean pool | 0.538 ± 0.036 | 0.280 ± 0.135 | 0.733 ± 0.152 | 0.452 ± 0.048 | 0.330 ± 0.088 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 43.2 | 63.8 | 61.0 | 80.0 |
| small ResNet + ECA, mean pool | 30.0 | 77.0 | 37.6 | 103.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.527 ± 0.017 | 0.458 ± 0.050 | 0.609 ± 0.086 | 0.587 ± 0.033 | 0.512 ± 0.025 |
| small ResNet + ECA, mean pool | 0.530 ± 0.026 | 0.452 ± 0.129 | 0.623 ± 0.127 | 0.591 ± 0.035 | 0.503 ± 0.079 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 61.8 | 73.2 | 44.2 | 68.8 |
| small ResNet + ECA, mean pool | 61.0 | 74.0 | 42.6 | 70.4 |
