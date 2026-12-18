# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.543 ± 0.018 | 0.370 ± 0.095 | 0.708 ± 0.072 | 0.547 ± 0.022 | 0.436 ± 0.075 |
| CNN + ECA, mean pool | 0.538 ± 0.029 | 0.326 ± 0.081 | 0.739 ± 0.084 | 0.546 ± 0.056 | 0.404 ± 0.064 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 45.2 | 76.8 | 37.4 | 90.6 |
| CNN + ECA, mean pool | 39.8 | 82.2 | 33.4 | 94.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.618 ± 0.011 | 0.550 ± 0.055 | 0.656 ± 0.042 | 0.465 ± 0.012 | 0.503 ± 0.021 |
| CNN + ECA, mean pool | 0.605 ± 0.042 | 0.505 ± 0.054 | 0.659 ± 0.057 | 0.448 ± 0.050 | 0.474 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 48.4 | 39.6 | 55.8 | 106.2 |
| CNN + ECA, mean pool | 44.4 | 43.6 | 55.2 | 106.8 |
