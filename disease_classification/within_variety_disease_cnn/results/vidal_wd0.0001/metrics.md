# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.561 ± 0.068 | 0.262 ± 0.096 | 0.596 ± 0.085 | 0.069 ± 0.012 | 0.108 ± 0.022 |
| CNN, mean pool | 0.439 ± 0.082 | 0.462 ± 0.125 | 0.437 ± 0.099 | 0.087 ± 0.021 | 0.146 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 6.8 | 19.2 | 90.6 | 133.4 |
| CNN, mean pool | 12.0 | 14.0 | 126.2 | 97.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.467 ± 0.021 | 0.405 ± 0.075 | 0.608 ± 0.117 | 0.702 ± 0.028 | 0.509 ± 0.055 |
| CNN, mean pool | 0.491 ± 0.036 | 0.469 ± 0.088 | 0.540 ± 0.096 | 0.697 ± 0.021 | 0.557 ± 0.061 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 70.0 | 103.0 | 30.2 | 46.8 |
| CNN, mean pool | 81.2 | 91.8 | 35.4 | 41.6 |
