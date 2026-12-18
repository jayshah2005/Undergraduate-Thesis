# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.569 ± 0.025 | 0.444 ± 0.060 | 0.688 ± 0.066 | 0.578 ± 0.043 | 0.500 ± 0.038 |
| small ResNet + ECA, mean pool | 0.551 ± 0.029 | 0.425 ± 0.109 | 0.672 ± 0.069 | 0.550 ± 0.037 | 0.475 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 54.2 | 67.8 | 40.0 | 88.0 |
| small ResNet + ECA, mean pool | 51.8 | 70.2 | 42.0 | 86.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.625 ± 0.021 | 0.434 ± 0.046 | 0.728 ± 0.054 | 0.468 ± 0.028 | 0.448 ± 0.019 |
| small ResNet + ECA, mean pool | 0.594 ± 0.045 | 0.502 ± 0.065 | 0.643 ± 0.098 | 0.439 ± 0.043 | 0.465 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 38.2 | 49.8 | 44.0 | 118.0 |
| small ResNet + ECA, mean pool | 44.2 | 43.8 | 57.8 | 104.2 |
