# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.551 ± 0.139 | 0.300 ± 0.150 | 0.580 ± 0.169 | 0.076 ± 0.019 | 0.119 ± 0.033 |
| CNN, mean pool | 0.517 ± 0.206 | 0.331 ± 0.186 | 0.538 ± 0.249 | 0.097 ± 0.060 | 0.124 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 7.8 | 18.2 | 94.0 | 130.0 |
| CNN, mean pool | 8.6 | 17.4 | 103.4 | 120.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.478 ± 0.009 | 0.416 ± 0.038 | 0.618 ± 0.084 | 0.713 ± 0.029 | 0.524 ± 0.025 |
| CNN, mean pool | 0.458 ± 0.013 | 0.369 ± 0.029 | 0.657 ± 0.030 | 0.707 ± 0.009 | 0.484 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 72.0 | 101.0 | 29.4 | 47.6 |
| CNN, mean pool | 63.8 | 109.2 | 26.4 | 50.6 |
