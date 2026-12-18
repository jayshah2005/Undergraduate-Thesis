# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.474 ± 0.099 | 0.438 ± 0.169 | 0.478 ± 0.129 | 0.086 ± 0.020 | 0.142 ± 0.038 |
| small ResNet + ECA, mean pool | 0.426 ± 0.070 | 0.515 ± 0.111 | 0.415 ± 0.089 | 0.092 ± 0.010 | 0.156 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 11.4 | 14.6 | 117.0 | 107.0 |
| small ResNet + ECA, mean pool | 13.4 | 12.6 | 131.0 | 93.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.478 ± 0.026 | 0.459 ± 0.079 | 0.519 ± 0.102 | 0.683 ± 0.013 | 0.545 ± 0.056 |
| small ResNet + ECA, mean pool | 0.521 ± 0.043 | 0.488 ± 0.101 | 0.595 ± 0.135 | 0.734 ± 0.044 | 0.580 ± 0.065 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 79.4 | 93.6 | 37.0 | 40.0 |
| small ResNet + ECA, mean pool | 84.4 | 88.6 | 31.2 | 45.8 |
