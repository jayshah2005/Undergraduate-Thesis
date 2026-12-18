# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.528 ± 0.038 | 0.569 ± 0.053 | 0.489 ± 0.094 | 0.517 ± 0.038 | 0.540 ± 0.030 |
| small ResNet + ECA, mean pool | 0.541 ± 0.012 | 0.587 ± 0.062 | 0.497 ± 0.062 | 0.527 ± 0.012 | 0.554 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 69.4 | 52.6 | 65.4 | 62.6 |
| small ResNet + ECA, mean pool | 71.6 | 50.4 | 64.4 | 63.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.599 ± 0.041 | 0.432 ± 0.081 | 0.690 ± 0.086 | 0.437 ± 0.047 | 0.429 ± 0.048 |
| small ResNet + ECA, mean pool | 0.598 ± 0.041 | 0.468 ± 0.029 | 0.669 ± 0.079 | 0.440 ± 0.043 | 0.451 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 38.0 | 50.0 | 50.2 | 111.8 |
| small ResNet + ECA, mean pool | 41.2 | 46.8 | 53.6 | 108.4 |
