# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.553 ± 0.021 | 0.343 ± 0.147 | 0.753 ± 0.104 | 0.569 ± 0.018 | 0.411 ± 0.132 |
| CNN, mean pool | 0.542 ± 0.039 | 0.415 ± 0.089 | 0.662 ± 0.106 | 0.544 ± 0.058 | 0.465 ± 0.068 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41.8 | 80.2 | 31.6 | 96.4 |
| CNN, mean pool | 50.6 | 71.4 | 43.2 | 84.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.611 ± 0.029 | 0.473 ± 0.090 | 0.686 ± 0.043 | 0.449 ± 0.038 | 0.459 ± 0.058 |
| CNN, mean pool | 0.607 ± 0.005 | 0.470 ± 0.029 | 0.681 ± 0.018 | 0.445 ± 0.007 | 0.457 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41.6 | 46.4 | 50.8 | 111.2 |
| CNN, mean pool | 41.4 | 46.6 | 51.6 | 110.4 |
