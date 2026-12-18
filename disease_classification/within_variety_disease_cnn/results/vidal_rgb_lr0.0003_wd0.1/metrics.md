# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.562 ± 0.068 | 0.377 ± 0.145 | 0.584 ± 0.092 | 0.092 ± 0.019 | 0.147 ± 0.037 |
| CNN, mean pool | 0.608 ± 0.044 | 0.246 ± 0.097 | 0.650 ± 0.054 | 0.075 ± 0.022 | 0.114 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 9.8 | 16.2 | 93.2 | 130.8 |
| CNN, mean pool | 6.4 | 19.6 | 78.4 | 145.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.438 ± 0.032 | 0.319 ± 0.079 | 0.704 ± 0.097 | 0.710 ± 0.032 | 0.435 ± 0.081 |
| CNN, mean pool | 0.453 ± 0.017 | 0.365 ± 0.054 | 0.649 ± 0.078 | 0.703 ± 0.020 | 0.478 ± 0.046 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 55.2 | 117.8 | 22.8 | 54.2 |
| CNN, mean pool | 63.2 | 109.8 | 27.0 | 50.0 |
