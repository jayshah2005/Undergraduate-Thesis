# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.549 ± 0.034 | 0.518 ± 0.081 | 0.578 ± 0.083 | 0.540 ± 0.041 | 0.526 ± 0.050 |
| CNN + ECA, mean pool | 0.551 ± 0.022 | 0.431 ± 0.038 | 0.666 ± 0.024 | 0.551 ± 0.027 | 0.483 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 63.2 | 58.8 | 54.0 | 74.0 |
| CNN + ECA, mean pool | 52.6 | 69.4 | 42.8 | 85.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.625 ± 0.018 | 0.507 ± 0.086 | 0.689 ± 0.067 | 0.471 ± 0.020 | 0.485 ± 0.038 |
| CNN + ECA, mean pool | 0.628 ± 0.038 | 0.425 ± 0.057 | 0.738 ± 0.078 | 0.476 ± 0.053 | 0.445 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 44.6 | 43.4 | 50.4 | 111.6 |
| CNN + ECA, mean pool | 37.4 | 50.6 | 42.4 | 119.6 |
