# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.500 ± 0.044 | 0.408 ± 0.044 | 0.511 ± 0.049 | 0.089 ± 0.011 | 0.145 ± 0.017 |
| CNN + ECA, mean pool | 0.445 ± 0.100 | 0.369 ± 0.129 | 0.454 ± 0.121 | 0.072 ± 0.017 | 0.120 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 10.6 | 15.4 | 109.6 | 114.4 |
| CNN + ECA, mean pool | 9.6 | 16.4 | 122.4 | 101.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.504 ± 0.021 | 0.477 ± 0.034 | 0.564 ± 0.054 | 0.711 ± 0.021 | 0.571 ± 0.026 |
| CNN + ECA, mean pool | 0.503 ± 0.046 | 0.464 ± 0.071 | 0.592 ± 0.087 | 0.719 ± 0.040 | 0.561 ± 0.062 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 82.6 | 90.4 | 33.6 | 43.4 |
| CNN + ECA, mean pool | 80.2 | 92.8 | 31.4 | 45.6 |
