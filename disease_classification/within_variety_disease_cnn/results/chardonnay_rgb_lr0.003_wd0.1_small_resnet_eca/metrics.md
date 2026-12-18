# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.542 ± 0.030 | 0.498 ± 0.072 | 0.584 ± 0.069 | 0.534 ± 0.033 | 0.513 ± 0.046 |
| small ResNet + ECA, mean pool | 0.546 ± 0.024 | 0.467 ± 0.041 | 0.622 ± 0.056 | 0.542 ± 0.033 | 0.501 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 60.8 | 61.2 | 53.2 | 74.8 |
| small ResNet + ECA, mean pool | 57.0 | 65.0 | 48.4 | 79.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.630 ± 0.017 | 0.391 ± 0.146 | 0.759 ± 0.081 | 0.468 ± 0.034 | 0.415 ± 0.089 |
| small ResNet + ECA, mean pool | 0.618 ± 0.013 | 0.455 ± 0.103 | 0.707 ± 0.058 | 0.456 ± 0.021 | 0.451 ± 0.062 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 34.4 | 53.6 | 39.0 | 123.0 |
| small ResNet + ECA, mean pool | 40.0 | 48.0 | 47.4 | 114.6 |
