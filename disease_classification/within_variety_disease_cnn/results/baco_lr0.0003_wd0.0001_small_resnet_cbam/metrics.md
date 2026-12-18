# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.521 ± 0.063 | 0.596 ± 0.178 | 0.464 ± 0.204 | 0.464 ± 0.052 | 0.510 ± 0.072 |
| small ResNet + CBAM, mean pool | 0.509 ± 0.034 | 0.536 ± 0.086 | 0.488 ± 0.112 | 0.445 ± 0.027 | 0.483 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 63.8 | 43.2 | 75.6 | 65.4 |
| small ResNet + CBAM, mean pool | 57.4 | 49.6 | 72.2 | 68.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.504 ± 0.012 | 0.453 ± 0.091 | 0.565 ± 0.110 | 0.557 ± 0.017 | 0.495 ± 0.053 |
| small ResNet + CBAM, mean pool | 0.499 ± 0.022 | 0.409 ± 0.088 | 0.607 ± 0.089 | 0.555 ± 0.025 | 0.466 ± 0.062 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 61.2 | 73.8 | 49.2 | 63.8 |
| small ResNet + CBAM, mean pool | 55.2 | 79.8 | 44.4 | 68.6 |
