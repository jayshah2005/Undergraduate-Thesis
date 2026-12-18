# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.450 ± 0.107 | 0.431 ± 0.206 | 0.453 ± 0.141 | 0.080 ± 0.022 | 0.134 ± 0.041 |
| small ResNet + ECA, mean pool | 0.549 ± 0.085 | 0.369 ± 0.120 | 0.570 ± 0.102 | 0.090 ± 0.020 | 0.144 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 11.2 | 14.8 | 122.6 | 101.4 |
| small ResNet + ECA, mean pool | 9.6 | 16.4 | 96.4 | 127.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.466 ± 0.008 | 0.380 ± 0.030 | 0.660 ± 0.068 | 0.718 ± 0.029 | 0.496 ± 0.021 |
| small ResNet + ECA, mean pool | 0.484 ± 0.034 | 0.432 ± 0.035 | 0.600 ± 0.068 | 0.709 ± 0.041 | 0.537 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 65.8 | 107.2 | 26.2 | 50.8 |
| small ResNet + ECA, mean pool | 74.8 | 98.2 | 30.8 | 46.2 |
