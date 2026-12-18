# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.556 ± 0.028 | 0.511 ± 0.085 | 0.598 ± 0.112 | 0.553 ± 0.036 | 0.527 ± 0.039 |
| small ResNet + ECA, mean pool | 0.550 ± 0.025 | 0.477 ± 0.076 | 0.619 ± 0.072 | 0.545 ± 0.030 | 0.506 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 62.4 | 59.6 | 51.4 | 76.6 |
| small ResNet + ECA, mean pool | 58.2 | 63.8 | 48.8 | 79.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.606 ± 0.046 | 0.543 ± 0.063 | 0.641 ± 0.102 | 0.457 ± 0.038 | 0.493 ± 0.014 |
| small ResNet + ECA, mean pool | 0.601 ± 0.047 | 0.507 ± 0.155 | 0.652 ± 0.137 | 0.446 ± 0.037 | 0.464 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 47.8 | 40.2 | 58.2 | 103.8 |
| small ResNet + ECA, mean pool | 44.6 | 43.4 | 56.4 | 105.6 |
