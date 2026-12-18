# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.513 ± 0.052 | 0.574 ± 0.111 | 0.455 ± 0.095 | 0.500 ± 0.047 | 0.532 ± 0.068 |
| small ResNet + CBAM, mean pool | 0.545 ± 0.031 | 0.557 ± 0.112 | 0.533 ± 0.155 | 0.539 ± 0.037 | 0.540 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 70.0 | 52.0 | 69.8 | 58.2 |
| small ResNet + CBAM, mean pool | 68.0 | 54.0 | 59.8 | 68.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.592 ± 0.087 | 0.407 ± 0.100 | 0.693 ± 0.184 | 0.441 ± 0.069 | 0.411 ± 0.032 |
| small ResNet + CBAM, mean pool | 0.539 ± 0.072 | 0.473 ± 0.087 | 0.575 ± 0.156 | 0.389 ± 0.052 | 0.418 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 35.8 | 52.2 | 49.8 | 112.2 |
| small ResNet + CBAM, mean pool | 41.6 | 46.4 | 68.8 | 93.2 |
