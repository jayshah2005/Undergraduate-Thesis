# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.540 ± 0.065 | 0.508 ± 0.134 | 0.565 ± 0.144 | 0.474 ± 0.060 | 0.484 ± 0.074 |
| CNN + ECA, mean pool | 0.588 ± 0.015 | 0.553 ± 0.156 | 0.614 ± 0.111 | 0.522 ± 0.019 | 0.528 ± 0.075 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 54.4 | 52.6 | 61.4 | 79.6 |
| CNN + ECA, mean pool | 59.2 | 47.8 | 54.4 | 86.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.496 ± 0.034 | 0.529 ± 0.237 | 0.457 ± 0.255 | 0.542 ± 0.028 | 0.508 ± 0.143 |
| CNN + ECA, mean pool | 0.506 ± 0.038 | 0.436 ± 0.192 | 0.589 ± 0.147 | 0.552 ± 0.025 | 0.472 ± 0.128 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 71.4 | 63.6 | 61.4 | 51.6 |
| CNN + ECA, mean pool | 58.8 | 76.2 | 46.4 | 66.6 |
