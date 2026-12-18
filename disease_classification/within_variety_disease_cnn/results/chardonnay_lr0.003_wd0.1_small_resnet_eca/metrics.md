# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.545 ± 0.029 | 0.497 ± 0.048 | 0.591 ± 0.086 | 0.540 ± 0.041 | 0.515 ± 0.022 |
| small ResNet + ECA, mean pool | 0.526 ± 0.017 | 0.603 ± 0.072 | 0.452 ± 0.099 | 0.514 ± 0.019 | 0.552 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 60.6 | 61.4 | 52.4 | 75.6 |
| small ResNet + ECA, mean pool | 73.6 | 48.4 | 70.2 | 57.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.600 ± 0.042 | 0.493 ± 0.041 | 0.658 ± 0.082 | 0.445 ± 0.046 | 0.465 ± 0.017 |
| small ResNet + ECA, mean pool | 0.591 ± 0.046 | 0.450 ± 0.045 | 0.668 ± 0.094 | 0.433 ± 0.055 | 0.437 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 43.4 | 44.6 | 55.4 | 106.6 |
| small ResNet + ECA, mean pool | 39.6 | 48.4 | 53.8 | 108.2 |
