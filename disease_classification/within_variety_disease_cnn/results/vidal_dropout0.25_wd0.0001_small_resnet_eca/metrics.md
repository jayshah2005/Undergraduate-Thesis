# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.390 ± 0.098 | 0.500 ± 0.165 | 0.377 ± 0.127 | 0.084 ± 0.015 | 0.143 ± 0.028 |
| small ResNet + ECA, mean pool | 0.374 ± 0.074 | 0.531 ± 0.107 | 0.355 ± 0.094 | 0.087 ± 0.006 | 0.149 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 13.0 | 13.0 | 139.6 | 84.4 |
| small ResNet + ECA, mean pool | 13.8 | 12.2 | 144.4 | 79.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.455 ± 0.041 | 0.425 ± 0.099 | 0.522 ± 0.097 | 0.665 ± 0.014 | 0.514 ± 0.079 |
| small ResNet + ECA, mean pool | 0.523 ± 0.040 | 0.546 ± 0.102 | 0.473 ± 0.123 | 0.701 ± 0.023 | 0.609 ± 0.066 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 73.6 | 99.4 | 36.8 | 40.2 |
| small ResNet + ECA, mean pool | 94.4 | 78.6 | 40.6 | 36.4 |
