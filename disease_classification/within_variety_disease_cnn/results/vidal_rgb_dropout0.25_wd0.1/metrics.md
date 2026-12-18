# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.593 ± 0.121 | 0.285 ± 0.145 | 0.629 ± 0.151 | 0.079 ± 0.014 | 0.122 ± 0.029 |
| CNN, mean pool | 0.542 ± 0.229 | 0.362 ± 0.232 | 0.562 ± 0.281 | 0.110 ± 0.068 | 0.136 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 7.4 | 18.6 | 83.2 | 140.8 |
| CNN, mean pool | 9.4 | 16.6 | 98.0 | 126.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.469 ± 0.008 | 0.397 ± 0.021 | 0.631 ± 0.030 | 0.707 ± 0.010 | 0.508 ± 0.016 |
| CNN, mean pool | 0.464 ± 0.009 | 0.377 ± 0.017 | 0.660 ± 0.025 | 0.714 ± 0.011 | 0.493 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 68.6 | 104.4 | 28.4 | 48.6 |
| CNN, mean pool | 65.2 | 107.8 | 26.2 | 50.8 |
