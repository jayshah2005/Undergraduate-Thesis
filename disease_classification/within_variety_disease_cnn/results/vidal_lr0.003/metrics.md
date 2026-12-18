# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.470 ± 0.048 | 0.392 ± 0.150 | 0.479 ± 0.063 | 0.079 ± 0.024 | 0.131 ± 0.042 |
| CNN, mean pool | 0.409 ± 0.116 | 0.408 ± 0.252 | 0.409 ± 0.155 | 0.067 ± 0.035 | 0.115 ± 0.063 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10.2 | 15.8 | 116.8 | 107.2 |
| CNN, mean pool | 10.6 | 15.4 | 132.4 | 91.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.548 ± 0.040 | 0.598 ± 0.097 | 0.436 ± 0.095 | 0.705 ± 0.010 | 0.643 ± 0.056 |
| CNN, mean pool | 0.499 ± 0.053 | 0.473 ± 0.115 | 0.558 ± 0.107 | 0.707 ± 0.025 | 0.560 ± 0.087 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 103.4 | 69.6 | 43.4 | 33.6 |
| CNN, mean pool | 81.8 | 91.2 | 34.0 | 43.0 |
