# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.472 ± 0.034 | 0.351 ± 0.099 | 0.563 ± 0.074 | 0.375 ± 0.047 | 0.360 ± 0.076 |
| CNN + ECA, mean pool | 0.504 ± 0.032 | 0.406 ± 0.137 | 0.579 ± 0.139 | 0.420 ± 0.040 | 0.404 ± 0.087 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 37.6 | 69.4 | 61.6 | 79.4 |
| CNN + ECA, mean pool | 43.4 | 63.6 | 59.4 | 81.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.493 ± 0.022 | 0.364 ± 0.069 | 0.646 ± 0.039 | 0.549 ± 0.022 | 0.436 ± 0.056 |
| CNN + ECA, mean pool | 0.492 ± 0.009 | 0.323 ± 0.055 | 0.694 ± 0.056 | 0.558 ± 0.016 | 0.407 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 49.2 | 85.8 | 40.0 | 73.0 |
| CNN + ECA, mean pool | 43.6 | 91.4 | 34.6 | 78.4 |
