# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.558 ± 0.032 | 0.564 ± 0.076 | 0.552 ± 0.117 | 0.550 ± 0.039 | 0.553 ± 0.030 |
| small ResNet + ECA, mean pool | 0.546 ± 0.031 | 0.564 ± 0.082 | 0.528 ± 0.100 | 0.535 ± 0.031 | 0.546 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 68.8 | 53.2 | 57.4 | 70.6 |
| small ResNet + ECA, mean pool | 68.8 | 53.2 | 60.4 | 67.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.577 ± 0.027 | 0.473 ± 0.037 | 0.633 ± 0.051 | 0.413 ± 0.028 | 0.440 ± 0.022 |
| small ResNet + ECA, mean pool | 0.519 ± 0.049 | 0.523 ± 0.065 | 0.517 ± 0.095 | 0.373 ± 0.031 | 0.433 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 41.6 | 46.4 | 59.4 | 102.6 |
| small ResNet + ECA, mean pool | 46.0 | 42.0 | 78.2 | 83.8 |
