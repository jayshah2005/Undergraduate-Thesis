# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.530 ± 0.031 | 0.410 ± 0.059 | 0.644 ± 0.087 | 0.526 ± 0.044 | 0.458 ± 0.036 |
| CNN + ECA, mean pool | 0.540 ± 0.008 | 0.446 ± 0.099 | 0.630 ± 0.084 | 0.534 ± 0.008 | 0.482 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 50.0 | 72.0 | 45.6 | 82.4 |
| CNN + ECA, mean pool | 54.4 | 67.6 | 47.4 | 80.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.600 ± 0.038 | 0.525 ± 0.072 | 0.641 ± 0.073 | 0.445 ± 0.039 | 0.479 ± 0.040 |
| CNN + ECA, mean pool | 0.642 ± 0.011 | 0.423 ± 0.121 | 0.762 ± 0.075 | 0.492 ± 0.018 | 0.447 ± 0.067 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 46.2 | 41.8 | 58.2 | 103.8 |
| CNN + ECA, mean pool | 37.2 | 50.8 | 38.6 | 123.4 |
