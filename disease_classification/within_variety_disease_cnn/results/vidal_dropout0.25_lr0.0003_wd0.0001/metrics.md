# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.498 ± 0.140 | 0.400 ± 0.111 | 0.510 ± 0.165 | 0.091 ± 0.026 | 0.145 ± 0.031 |
| CNN, mean pool | 0.486 ± 0.156 | 0.431 ± 0.132 | 0.492 ± 0.186 | 0.093 ± 0.027 | 0.150 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10.4 | 15.6 | 109.8 | 114.2 |
| CNN, mean pool | 11.2 | 14.8 | 113.8 | 110.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.470 ± 0.022 | 0.425 ± 0.048 | 0.569 ± 0.053 | 0.689 ± 0.015 | 0.525 ± 0.038 |
| CNN, mean pool | 0.468 ± 0.018 | 0.437 ± 0.024 | 0.538 ± 0.015 | 0.680 ± 0.015 | 0.532 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 73.6 | 99.4 | 33.2 | 43.8 |
| CNN, mean pool | 75.6 | 97.4 | 35.6 | 41.4 |
