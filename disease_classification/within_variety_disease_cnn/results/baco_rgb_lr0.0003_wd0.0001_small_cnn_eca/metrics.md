# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.494 ± 0.063 | 0.222 ± 0.175 | 0.699 ± 0.170 | 0.343 ± 0.104 | 0.244 ± 0.176 |
| CNN + ECA, mean pool | 0.452 ± 0.050 | 0.407 ± 0.159 | 0.487 ± 0.192 | 0.378 ± 0.037 | 0.378 ± 0.085 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 23.8 | 83.2 | 42.4 | 98.6 |
| CNN + ECA, mean pool | 43.6 | 63.4 | 72.4 | 68.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.488 ± 0.015 | 0.335 ± 0.081 | 0.671 ± 0.115 | 0.555 ± 0.037 | 0.411 ± 0.053 |
| CNN + ECA, mean pool | 0.506 ± 0.009 | 0.376 ± 0.095 | 0.662 ± 0.099 | 0.573 ± 0.012 | 0.448 ± 0.070 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 45.2 | 89.8 | 37.2 | 75.8 |
| CNN + ECA, mean pool | 50.8 | 84.2 | 38.2 | 74.8 |
