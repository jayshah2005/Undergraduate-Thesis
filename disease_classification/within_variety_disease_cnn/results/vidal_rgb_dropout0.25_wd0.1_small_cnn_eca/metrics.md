# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.564 ± 0.094 | 0.285 ± 0.138 | 0.596 ± 0.114 | 0.075 ± 0.022 | 0.117 ± 0.037 |
| CNN + ECA, mean pool | 0.564 ± 0.088 | 0.346 ± 0.184 | 0.589 ± 0.115 | 0.086 ± 0.025 | 0.136 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 7.4 | 18.6 | 90.4 | 133.6 |
| CNN + ECA, mean pool | 9.0 | 17.0 | 92.0 | 132.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.471 ± 0.045 | 0.392 ± 0.082 | 0.649 ± 0.038 | 0.713 ± 0.018 | 0.503 ± 0.069 |
| CNN + ECA, mean pool | 0.467 ± 0.008 | 0.406 ± 0.031 | 0.605 ± 0.049 | 0.699 ± 0.011 | 0.513 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 67.8 | 105.2 | 27.0 | 50.0 |
| CNN + ECA, mean pool | 70.2 | 102.8 | 30.4 | 46.6 |
