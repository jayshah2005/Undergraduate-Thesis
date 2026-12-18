# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.496 ± 0.083 | 0.374 ± 0.093 | 0.589 ± 0.126 | 0.413 ± 0.085 | 0.389 ± 0.083 |
| CNN + ECA, mean pool | 0.533 ± 0.030 | 0.424 ± 0.125 | 0.616 ± 0.132 | 0.459 ± 0.027 | 0.432 ± 0.068 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 40.0 | 67.0 | 58.0 | 83.0 |
| CNN + ECA, mean pool | 45.4 | 61.6 | 54.2 | 86.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.506 ± 0.016 | 0.372 ± 0.062 | 0.665 ± 0.044 | 0.569 ± 0.014 | 0.448 ± 0.047 |
| CNN + ECA, mean pool | 0.514 ± 0.032 | 0.434 ± 0.109 | 0.609 ± 0.081 | 0.568 ± 0.029 | 0.487 ± 0.075 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 50.2 | 84.8 | 37.8 | 75.2 |
| CNN + ECA, mean pool | 58.6 | 76.4 | 44.2 | 68.8 |
