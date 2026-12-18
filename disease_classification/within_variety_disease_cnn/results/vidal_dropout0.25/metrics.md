# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.423 ± 0.064 | 0.515 ± 0.155 | 0.412 ± 0.079 | 0.091 ± 0.024 | 0.155 ± 0.042 |
| CNN, mean pool | 0.397 ± 0.074 | 0.446 ± 0.093 | 0.391 ± 0.090 | 0.078 ± 0.010 | 0.133 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 13.4 | 12.6 | 131.6 | 92.4 |
| CNN, mean pool | 11.6 | 14.4 | 136.4 | 87.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.467 ± 0.022 | 0.428 ± 0.033 | 0.556 ± 0.077 | 0.685 ± 0.033 | 0.526 ± 0.026 |
| CNN, mean pool | 0.478 ± 0.045 | 0.436 ± 0.102 | 0.574 ± 0.100 | 0.697 ± 0.024 | 0.531 ± 0.077 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 74.0 | 99.0 | 34.2 | 42.8 |
| CNN, mean pool | 75.4 | 97.6 | 32.8 | 44.2 |
