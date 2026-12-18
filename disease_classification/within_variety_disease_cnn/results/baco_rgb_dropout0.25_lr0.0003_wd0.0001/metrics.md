# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.436 ± 0.036 | 0.323 ± 0.146 | 0.522 ± 0.104 | 0.328 ± 0.067 | 0.321 ± 0.104 |
| CNN, mean pool | 0.434 ± 0.028 | 0.194 ± 0.109 | 0.616 ± 0.100 | 0.264 ± 0.068 | 0.219 ± 0.091 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 34.6 | 72.4 | 67.4 | 73.6 |
| CNN, mean pool | 20.8 | 86.2 | 54.2 | 86.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.506 ± 0.017 | 0.424 ± 0.081 | 0.604 ± 0.075 | 0.560 ± 0.020 | 0.480 ± 0.052 |
| CNN, mean pool | 0.510 ± 0.004 | 0.437 ± 0.090 | 0.598 ± 0.105 | 0.568 ± 0.015 | 0.489 ± 0.054 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 57.2 | 77.8 | 44.8 | 68.2 |
| CNN, mean pool | 59.0 | 76.0 | 45.4 | 67.6 |
