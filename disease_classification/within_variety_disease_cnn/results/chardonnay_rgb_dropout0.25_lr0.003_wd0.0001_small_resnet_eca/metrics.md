# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.546 ± 0.018 | 0.477 ± 0.088 | 0.613 ± 0.110 | 0.545 ± 0.030 | 0.503 ± 0.041 |
| small ResNet + ECA, mean pool | 0.538 ± 0.024 | 0.515 ± 0.053 | 0.559 ± 0.069 | 0.528 ± 0.027 | 0.520 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 58.2 | 63.8 | 49.6 | 78.4 |
| small ResNet + ECA, mean pool | 62.8 | 59.2 | 56.4 | 71.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.621 ± 0.026 | 0.443 ± 0.149 | 0.717 ± 0.071 | 0.454 ± 0.049 | 0.442 ± 0.098 |
| small ResNet + ECA, mean pool | 0.621 ± 0.041 | 0.523 ± 0.092 | 0.674 ± 0.110 | 0.473 ± 0.037 | 0.491 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 39.0 | 49.0 | 45.8 | 116.2 |
| small ResNet + ECA, mean pool | 46.0 | 42.0 | 52.8 | 109.2 |
