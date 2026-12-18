# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.554 ± 0.023 | 0.459 ± 0.029 | 0.644 ± 0.060 | 0.553 ± 0.030 | 0.501 ± 0.018 |
| small ResNet + ECA, mean pool | 0.544 ± 0.053 | 0.587 ± 0.036 | 0.503 ± 0.121 | 0.535 ± 0.051 | 0.558 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 56.0 | 66.0 | 45.6 | 82.4 |
| small ResNet + ECA, mean pool | 71.6 | 50.4 | 63.6 | 64.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.625 ± 0.042 | 0.505 ± 0.069 | 0.690 ± 0.100 | 0.479 ± 0.054 | 0.486 ± 0.015 |
| small ResNet + ECA, mean pool | 0.621 ± 0.037 | 0.443 ± 0.030 | 0.717 ± 0.063 | 0.464 ± 0.046 | 0.452 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 44.4 | 43.6 | 50.2 | 111.8 |
| small ResNet + ECA, mean pool | 39.0 | 49.0 | 45.8 | 116.2 |
