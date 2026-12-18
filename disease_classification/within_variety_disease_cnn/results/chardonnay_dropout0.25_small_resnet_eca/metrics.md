# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.558 ± 0.020 | 0.546 ± 0.066 | 0.569 ± 0.082 | 0.549 ± 0.026 | 0.545 ± 0.029 |
| small ResNet + ECA, mean pool | 0.541 ± 0.046 | 0.584 ± 0.070 | 0.500 ± 0.132 | 0.531 ± 0.042 | 0.553 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 66.6 | 55.4 | 55.2 | 72.8 |
| small ResNet + ECA, mean pool | 71.2 | 50.8 | 64.0 | 64.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.597 ± 0.050 | 0.464 ± 0.055 | 0.669 ± 0.100 | 0.443 ± 0.064 | 0.448 ± 0.021 |
| small ResNet + ECA, mean pool | 0.573 ± 0.087 | 0.473 ± 0.102 | 0.627 ± 0.168 | 0.426 ± 0.078 | 0.437 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 40.8 | 47.2 | 53.6 | 108.4 |
| small ResNet + ECA, mean pool | 41.6 | 46.4 | 60.4 | 101.6 |
