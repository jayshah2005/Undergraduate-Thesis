# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.578 ± 0.069 | 0.377 ± 0.185 | 0.601 ± 0.099 | 0.094 ± 0.025 | 0.149 ± 0.047 |
| CNN, mean pool | 0.592 ± 0.049 | 0.269 ± 0.144 | 0.629 ± 0.068 | 0.074 ± 0.027 | 0.116 ± 0.046 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 9.8 | 16.2 | 89.4 | 134.6 |
| CNN, mean pool | 7.0 | 19.0 | 83.0 | 141.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.445 ± 0.041 | 0.342 ± 0.106 | 0.675 ± 0.109 | 0.704 ± 0.013 | 0.452 ± 0.106 |
| CNN, mean pool | 0.452 ± 0.025 | 0.358 ± 0.065 | 0.662 ± 0.068 | 0.705 ± 0.010 | 0.472 ± 0.060 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 59.2 | 113.8 | 25.0 | 52.0 |
| CNN, mean pool | 62.0 | 111.0 | 26.0 | 51.0 |
