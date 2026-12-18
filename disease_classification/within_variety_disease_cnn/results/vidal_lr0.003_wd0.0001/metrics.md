# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.452 ± 0.102 | 0.485 ± 0.129 | 0.448 ± 0.126 | 0.093 ± 0.013 | 0.154 ± 0.022 |
| CNN, mean pool | 0.362 ± 0.087 | 0.515 ± 0.058 | 0.345 ± 0.103 | 0.084 ± 0.006 | 0.144 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 12.6 | 13.4 | 123.6 | 100.4 |
| CNN, mean pool | 13.4 | 12.6 | 146.8 | 77.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.524 ± 0.075 | 0.524 ± 0.156 | 0.525 ± 0.116 | 0.710 ± 0.020 | 0.594 ± 0.099 |
| CNN, mean pool | 0.498 ± 0.019 | 0.452 ± 0.047 | 0.600 ± 0.127 | 0.723 ± 0.054 | 0.554 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 90.6 | 82.4 | 36.6 | 40.4 |
| CNN, mean pool | 78.2 | 94.8 | 30.8 | 46.2 |
