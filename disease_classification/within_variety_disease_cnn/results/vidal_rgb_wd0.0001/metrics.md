# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.516 ± 0.108 | 0.392 ± 0.123 | 0.530 ± 0.131 | 0.089 ± 0.015 | 0.143 ± 0.025 |
| CNN, mean pool | 0.563 ± 0.228 | 0.285 ± 0.215 | 0.596 ± 0.279 | 0.060 ± 0.035 | 0.097 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10.2 | 15.8 | 105.2 | 118.8 |
| CNN, mean pool | 7.4 | 18.6 | 90.6 | 133.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.470 ± 0.013 | 0.372 ± 0.018 | 0.688 ± 0.030 | 0.729 ± 0.019 | 0.493 ± 0.017 |
| CNN, mean pool | 0.462 ± 0.010 | 0.402 ± 0.037 | 0.595 ± 0.056 | 0.691 ± 0.012 | 0.508 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 64.4 | 108.6 | 24.0 | 53.0 |
| CNN, mean pool | 69.6 | 103.4 | 31.2 | 45.8 |
