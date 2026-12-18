# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.486 ± 0.127 | 0.485 ± 0.256 | 0.486 ± 0.167 | 0.095 ± 0.029 | 0.158 ± 0.051 |
| small ResNet + ECA, mean pool | 0.489 ± 0.070 | 0.415 ± 0.057 | 0.497 ± 0.083 | 0.088 ± 0.009 | 0.145 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 12.6 | 13.4 | 115.2 | 108.8 |
| small ResNet + ECA, mean pool | 10.8 | 15.2 | 112.6 | 111.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.462 ± 0.013 | 0.412 ± 0.039 | 0.574 ± 0.048 | 0.685 ± 0.007 | 0.513 ± 0.030 |
| small ResNet + ECA, mean pool | 0.474 ± 0.008 | 0.429 ± 0.039 | 0.574 ± 0.068 | 0.695 ± 0.017 | 0.529 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 71.2 | 101.8 | 32.8 | 44.2 |
| small ResNet + ECA, mean pool | 74.2 | 98.8 | 32.8 | 44.2 |
