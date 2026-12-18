# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.538 ± 0.060 | 0.579 ± 0.202 | 0.506 ± 0.204 | 0.478 ± 0.060 | 0.508 ± 0.092 |
| small ResNet + ECA, mean pool | 0.523 ± 0.038 | 0.497 ± 0.156 | 0.543 ± 0.159 | 0.457 ± 0.047 | 0.465 ± 0.071 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 62.0 | 45.0 | 69.6 | 71.4 |
| small ResNet + ECA, mean pool | 53.2 | 53.8 | 64.4 | 76.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.531 ± 0.007 | 0.538 ± 0.067 | 0.522 ± 0.072 | 0.574 ± 0.009 | 0.553 ± 0.034 |
| small ResNet + ECA, mean pool | 0.510 ± 0.016 | 0.427 ± 0.124 | 0.611 ± 0.127 | 0.569 ± 0.022 | 0.479 ± 0.074 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 72.6 | 62.4 | 54.0 | 59.0 |
| small ResNet + ECA, mean pool | 57.6 | 77.4 | 44.0 | 69.0 |
