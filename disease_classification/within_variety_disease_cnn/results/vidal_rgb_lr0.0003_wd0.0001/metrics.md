# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.562 ± 0.068 | 0.362 ± 0.145 | 0.586 ± 0.090 | 0.089 ± 0.020 | 0.142 ± 0.038 |
| CNN, mean pool | 0.614 ± 0.043 | 0.231 ± 0.090 | 0.659 ± 0.053 | 0.072 ± 0.021 | 0.109 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 9.4 | 16.6 | 92.8 | 131.2 |
| CNN, mean pool | 6.0 | 20.0 | 76.4 | 147.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.446 ± 0.039 | 0.324 ± 0.083 | 0.719 ± 0.103 | 0.724 ± 0.043 | 0.442 ± 0.086 |
| CNN, mean pool | 0.454 ± 0.018 | 0.368 ± 0.055 | 0.647 ± 0.073 | 0.702 ± 0.016 | 0.480 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 56.0 | 117.0 | 21.6 | 55.4 |
| CNN, mean pool | 63.6 | 109.4 | 27.2 | 49.8 |
