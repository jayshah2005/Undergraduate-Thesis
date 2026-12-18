# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.419 ± 0.069 | 0.446 ± 0.097 | 0.416 ± 0.083 | 0.081 ± 0.013 | 0.137 ± 0.023 |
| CNN, mean pool | 0.480 ± 0.095 | 0.392 ± 0.117 | 0.490 ± 0.118 | 0.081 ± 0.011 | 0.134 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 11.6 | 14.4 | 130.8 | 93.2 |
| CNN, mean pool | 10.2 | 15.8 | 114.2 | 109.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.503 ± 0.045 | 0.477 ± 0.064 | 0.561 ± 0.053 | 0.708 ± 0.036 | 0.569 ± 0.056 |
| CNN, mean pool | 0.468 ± 0.022 | 0.393 ± 0.035 | 0.636 ± 0.052 | 0.709 ± 0.027 | 0.505 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 82.6 | 90.4 | 33.8 | 43.2 |
| CNN, mean pool | 68.0 | 105.0 | 28.0 | 49.0 |
