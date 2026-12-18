# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.577 ± 0.070 | 0.377 ± 0.185 | 0.600 ± 0.100 | 0.093 ± 0.025 | 0.148 ± 0.047 |
| CNN, mean pool | 0.581 ± 0.042 | 0.285 ± 0.132 | 0.615 ± 0.058 | 0.077 ± 0.025 | 0.120 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 9.8 | 16.2 | 89.6 | 134.4 |
| CNN, mean pool | 7.4 | 18.6 | 86.2 | 137.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.443 ± 0.040 | 0.341 ± 0.104 | 0.673 ± 0.108 | 0.702 ± 0.010 | 0.450 ± 0.105 |
| CNN, mean pool | 0.450 ± 0.023 | 0.356 ± 0.065 | 0.660 ± 0.073 | 0.703 ± 0.010 | 0.469 ± 0.059 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 59.0 | 114.0 | 25.2 | 51.8 |
| CNN, mean pool | 61.6 | 111.4 | 26.2 | 50.8 |
