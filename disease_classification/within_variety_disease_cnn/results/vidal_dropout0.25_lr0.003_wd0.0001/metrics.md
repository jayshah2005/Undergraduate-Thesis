# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.473 ± 0.157 | 0.423 ± 0.224 | 0.479 ± 0.197 | 0.084 ± 0.020 | 0.137 ± 0.040 |
| CNN, mean pool | 0.370 ± 0.082 | 0.500 ± 0.077 | 0.354 ± 0.100 | 0.083 ± 0.003 | 0.141 ± 0.007 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 11.0 | 15.0 | 116.8 | 107.2 |
| CNN, mean pool | 13.0 | 13.0 | 144.6 | 79.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.510 ± 0.035 | 0.487 ± 0.071 | 0.564 ± 0.090 | 0.716 ± 0.030 | 0.577 ± 0.049 |
| CNN, mean pool | 0.486 ± 0.030 | 0.454 ± 0.046 | 0.558 ± 0.061 | 0.698 ± 0.030 | 0.550 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 84.2 | 88.8 | 33.6 | 43.4 |
| CNN, mean pool | 78.6 | 94.4 | 34.0 | 43.0 |
