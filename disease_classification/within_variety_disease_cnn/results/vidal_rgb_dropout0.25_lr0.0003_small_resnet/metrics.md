# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.578 ± 0.148 | 0.285 ± 0.173 | 0.613 ± 0.185 | 0.076 ± 0.015 | 0.116 ± 0.030 |
| small ResNet, mean pool | 0.521 ± 0.169 | 0.362 ± 0.171 | 0.539 ± 0.209 | 0.083 ± 0.003 | 0.132 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 7.4 | 18.6 | 86.8 | 137.2 |
| small ResNet, mean pool | 9.4 | 16.6 | 103.2 | 120.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.476 ± 0.011 | 0.420 ± 0.029 | 0.603 ± 0.077 | 0.705 ± 0.027 | 0.525 ± 0.018 |
| small ResNet, mean pool | 0.454 ± 0.022 | 0.391 ± 0.034 | 0.595 ± 0.034 | 0.684 ± 0.021 | 0.497 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 72.6 | 100.4 | 30.6 | 46.4 |
| small ResNet, mean pool | 67.6 | 105.4 | 31.2 | 45.8 |
