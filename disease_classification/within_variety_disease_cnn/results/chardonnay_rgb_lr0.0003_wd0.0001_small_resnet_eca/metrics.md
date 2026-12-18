# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.573 ± 0.025 | 0.452 ± 0.067 | 0.688 ± 0.056 | 0.581 ± 0.032 | 0.506 ± 0.045 |
| small ResNet + ECA, mean pool | 0.545 ± 0.034 | 0.411 ± 0.096 | 0.672 ± 0.042 | 0.539 ± 0.050 | 0.464 ± 0.082 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 55.2 | 66.8 | 40.0 | 88.0 |
| small ResNet + ECA, mean pool | 50.2 | 71.8 | 42.0 | 86.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.598 ± 0.024 | 0.477 ± 0.043 | 0.663 ± 0.033 | 0.435 ± 0.032 | 0.455 ± 0.034 |
| small ResNet + ECA, mean pool | 0.598 ± 0.038 | 0.470 ± 0.017 | 0.667 ± 0.055 | 0.437 ± 0.044 | 0.452 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 42.0 | 46.0 | 54.6 | 107.4 |
| small ResNet + ECA, mean pool | 41.4 | 46.6 | 54.0 | 108.0 |
