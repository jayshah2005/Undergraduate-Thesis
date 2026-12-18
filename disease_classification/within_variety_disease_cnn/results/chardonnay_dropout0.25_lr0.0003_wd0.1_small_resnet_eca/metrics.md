# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.540 ± 0.039 | 0.487 ± 0.167 | 0.591 ± 0.158 | 0.532 ± 0.060 | 0.496 ± 0.105 |
| small ResNet + ECA, mean pool | 0.553 ± 0.029 | 0.544 ± 0.042 | 0.561 ± 0.082 | 0.544 ± 0.034 | 0.543 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 59.4 | 62.6 | 52.4 | 75.6 |
| small ResNet + ECA, mean pool | 66.4 | 55.6 | 56.2 | 71.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.578 ± 0.082 | 0.448 ± 0.085 | 0.648 ± 0.155 | 0.430 ± 0.101 | 0.428 ± 0.047 |
| small ResNet + ECA, mean pool | 0.537 ± 0.076 | 0.493 ± 0.118 | 0.560 ± 0.161 | 0.388 ± 0.054 | 0.425 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 39.4 | 48.6 | 57.0 | 105.0 |
| small ResNet + ECA, mean pool | 43.4 | 44.6 | 71.2 | 90.8 |
