# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.577 ± 0.072 | 0.385 ± 0.178 | 0.599 ± 0.101 | 0.096 ± 0.023 | 0.152 ± 0.044 |
| CNN, mean pool | 0.583 ± 0.042 | 0.285 ± 0.132 | 0.618 ± 0.058 | 0.077 ± 0.025 | 0.121 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10.0 | 16.0 | 89.8 | 134.2 |
| CNN, mean pool | 7.4 | 18.6 | 85.6 | 138.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.444 ± 0.040 | 0.342 ± 0.104 | 0.673 ± 0.108 | 0.703 ± 0.011 | 0.451 ± 0.105 |
| CNN, mean pool | 0.452 ± 0.024 | 0.371 ± 0.070 | 0.634 ± 0.085 | 0.697 ± 0.016 | 0.480 ± 0.063 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 59.2 | 113.8 | 25.2 | 51.8 |
| CNN, mean pool | 64.2 | 108.8 | 28.2 | 48.8 |
