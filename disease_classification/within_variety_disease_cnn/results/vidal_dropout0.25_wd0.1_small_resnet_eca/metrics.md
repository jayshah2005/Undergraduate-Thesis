# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.389 ± 0.095 | 0.485 ± 0.111 | 0.378 ± 0.118 | 0.082 ± 0.006 | 0.140 ± 0.013 |
| small ResNet + ECA, mean pool | 0.381 ± 0.094 | 0.562 ± 0.111 | 0.360 ± 0.117 | 0.092 ± 0.003 | 0.158 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 12.6 | 13.4 | 139.4 | 84.6 |
| small ResNet + ECA, mean pool | 14.6 | 11.4 | 143.4 | 80.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.462 ± 0.035 | 0.423 ± 0.083 | 0.548 ± 0.085 | 0.677 ± 0.016 | 0.517 ± 0.070 |
| small ResNet + ECA, mean pool | 0.509 ± 0.033 | 0.502 ± 0.065 | 0.525 ± 0.062 | 0.703 ± 0.021 | 0.584 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 73.2 | 99.8 | 34.8 | 42.2 |
| small ResNet + ECA, mean pool | 86.8 | 86.2 | 36.6 | 40.4 |
