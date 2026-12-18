# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.550 ± 0.025 | 0.539 ± 0.082 | 0.561 ± 0.110 | 0.544 ± 0.038 | 0.537 ± 0.035 |
| small ResNet + ECA, mean pool | 0.553 ± 0.012 | 0.526 ± 0.078 | 0.578 ± 0.093 | 0.546 ± 0.022 | 0.532 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 65.8 | 56.2 | 56.2 | 71.8 |
| small ResNet + ECA, mean pool | 64.2 | 57.8 | 54.0 | 74.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.585 ± 0.034 | 0.477 ± 0.042 | 0.643 ± 0.070 | 0.424 ± 0.029 | 0.447 ± 0.016 |
| small ResNet + ECA, mean pool | 0.563 ± 0.080 | 0.482 ± 0.054 | 0.607 ± 0.144 | 0.414 ± 0.078 | 0.439 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 42.0 | 46.0 | 57.8 | 104.2 |
| small ResNet + ECA, mean pool | 42.4 | 45.6 | 63.6 | 98.4 |
