# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.425 ± 0.139 | 0.500 ± 0.136 | 0.416 ± 0.168 | 0.091 ± 0.016 | 0.153 ± 0.025 |
| CNN, mean pool | 0.492 ± 0.089 | 0.431 ± 0.107 | 0.499 ± 0.110 | 0.091 ± 0.010 | 0.149 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 13.0 | 13.0 | 130.8 | 93.2 |
| CNN, mean pool | 11.2 | 14.8 | 112.2 | 111.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.506 ± 0.033 | 0.477 ± 0.069 | 0.569 ± 0.049 | 0.713 ± 0.009 | 0.570 ± 0.051 |
| CNN, mean pool | 0.494 ± 0.024 | 0.474 ± 0.055 | 0.540 ± 0.085 | 0.700 ± 0.027 | 0.563 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 82.6 | 90.4 | 33.2 | 43.8 |
| CNN, mean pool | 82.0 | 91.0 | 35.4 | 41.6 |
