# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.551 ± 0.029 | 0.456 ± 0.050 | 0.642 ± 0.041 | 0.548 ± 0.036 | 0.497 ± 0.041 |
| small ResNet + ECA, mean pool | 0.542 ± 0.037 | 0.395 ± 0.131 | 0.681 ± 0.076 | 0.531 ± 0.063 | 0.447 ± 0.115 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 55.6 | 66.4 | 45.8 | 82.2 |
| small ResNet + ECA, mean pool | 48.2 | 73.8 | 40.8 | 87.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.601 ± 0.025 | 0.470 ± 0.040 | 0.672 ± 0.045 | 0.439 ± 0.031 | 0.453 ± 0.026 |
| small ResNet + ECA, mean pool | 0.592 ± 0.028 | 0.459 ± 0.019 | 0.664 ± 0.039 | 0.428 ± 0.032 | 0.442 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 41.4 | 46.6 | 53.2 | 108.8 |
| small ResNet + ECA, mean pool | 40.4 | 47.6 | 54.4 | 107.6 |
