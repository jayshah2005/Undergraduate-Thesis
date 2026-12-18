# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.550 ± 0.031 | 0.472 ± 0.135 | 0.625 ± 0.108 | 0.544 ± 0.040 | 0.498 ± 0.088 |
| small ResNet + ECA, mean pool | 0.550 ± 0.029 | 0.530 ± 0.102 | 0.569 ± 0.138 | 0.546 ± 0.042 | 0.531 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 57.6 | 64.4 | 48.0 | 80.0 |
| small ResNet + ECA, mean pool | 64.6 | 57.4 | 55.2 | 72.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.538 ± 0.092 | 0.464 ± 0.140 | 0.578 ± 0.209 | 0.396 ± 0.078 | 0.409 ± 0.042 |
| small ResNet + ECA, mean pool | 0.567 ± 0.102 | 0.473 ± 0.077 | 0.619 ± 0.177 | 0.423 ± 0.091 | 0.438 ± 0.059 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 40.8 | 47.2 | 68.4 | 93.6 |
| small ResNet + ECA, mean pool | 41.6 | 46.4 | 61.8 | 100.2 |
