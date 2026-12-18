# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.688 ± 0.043 | 0.192 ± 0.082 | 0.746 ± 0.057 | 0.078 ± 0.017 | 0.110 ± 0.030 |
| small ResNet + ECA, mean pool | 0.539 ± 0.084 | 0.369 ± 0.117 | 0.559 ± 0.103 | 0.088 ± 0.017 | 0.141 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 5.0 | 21.0 | 57.0 | 167.0 |
| small ResNet + ECA, mean pool | 9.6 | 16.4 | 98.8 | 125.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.466 ± 0.017 | 0.402 ± 0.040 | 0.610 ± 0.064 | 0.700 ± 0.020 | 0.510 ± 0.031 |
| small ResNet + ECA, mean pool | 0.461 ± 0.014 | 0.379 ± 0.038 | 0.644 ± 0.047 | 0.706 ± 0.011 | 0.492 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 69.6 | 103.4 | 30.0 | 47.0 |
| small ResNet + ECA, mean pool | 65.6 | 107.4 | 27.4 | 49.6 |
