# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.522 ± 0.128 | 0.362 ± 0.123 | 0.541 ± 0.156 | 0.084 ± 0.008 | 0.134 ± 0.018 |
| CNN, mean pool | 0.558 ± 0.060 | 0.300 ± 0.057 | 0.588 ± 0.067 | 0.079 ± 0.019 | 0.125 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 9.4 | 16.6 | 102.8 | 121.2 |
| CNN, mean pool | 7.8 | 18.2 | 92.2 | 131.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.487 ± 0.041 | 0.455 ± 0.077 | 0.558 ± 0.056 | 0.697 ± 0.020 | 0.549 ± 0.058 |
| CNN, mean pool | 0.473 ± 0.028 | 0.407 ± 0.052 | 0.621 ± 0.049 | 0.706 ± 0.021 | 0.515 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 78.8 | 94.2 | 34.0 | 43.0 |
| CNN, mean pool | 70.4 | 102.6 | 29.2 | 47.8 |
