# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.535 ± 0.069 | 0.424 ± 0.178 | 0.618 ± 0.120 | 0.452 ± 0.082 | 0.428 ± 0.128 |
| small ResNet + ECA, mean pool | 0.519 ± 0.053 | 0.589 ± 0.144 | 0.467 ± 0.132 | 0.457 ± 0.048 | 0.509 ± 0.072 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 45.4 | 61.6 | 53.8 | 87.2 |
| small ResNet + ECA, mean pool | 63.0 | 44.0 | 75.2 | 65.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.501 ± 0.037 | 0.404 ± 0.166 | 0.616 ± 0.131 | 0.553 ± 0.033 | 0.454 ± 0.116 |
| small ResNet + ECA, mean pool | 0.499 ± 0.041 | 0.391 ± 0.159 | 0.628 ± 0.100 | 0.543 ± 0.056 | 0.444 ± 0.135 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 54.6 | 80.4 | 43.4 | 69.6 |
| small ResNet + ECA, mean pool | 52.8 | 82.2 | 42.0 | 71.0 |
