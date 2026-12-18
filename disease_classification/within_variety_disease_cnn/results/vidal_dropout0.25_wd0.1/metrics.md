# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.416 ± 0.139 | 0.515 ± 0.114 | 0.404 ± 0.166 | 0.093 ± 0.014 | 0.156 ± 0.018 |
| CNN, mean pool | 0.397 ± 0.089 | 0.515 ± 0.097 | 0.383 ± 0.110 | 0.088 ± 0.006 | 0.151 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 13.4 | 12.6 | 133.4 | 90.6 |
| CNN, mean pool | 13.4 | 12.6 | 138.2 | 85.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.478 ± 0.049 | 0.440 ± 0.118 | 0.561 ± 0.140 | 0.694 ± 0.039 | 0.532 ± 0.086 |
| CNN, mean pool | 0.500 ± 0.024 | 0.472 ± 0.041 | 0.564 ± 0.074 | 0.709 ± 0.029 | 0.566 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 76.2 | 96.8 | 33.8 | 43.2 |
| CNN, mean pool | 81.6 | 91.4 | 33.6 | 43.4 |
