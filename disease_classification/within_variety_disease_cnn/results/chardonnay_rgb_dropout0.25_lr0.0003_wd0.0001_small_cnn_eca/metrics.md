# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.547 ± 0.018 | 0.392 ± 0.137 | 0.695 ± 0.151 | 0.568 ± 0.054 | 0.445 ± 0.097 |
| CNN + ECA, mean pool | 0.526 ± 0.046 | 0.320 ± 0.074 | 0.722 ± 0.099 | 0.528 ± 0.073 | 0.394 ± 0.070 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 47.8 | 74.2 | 39.0 | 89.0 |
| CNN + ECA, mean pool | 39.0 | 83.0 | 35.6 | 92.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.607 ± 0.023 | 0.459 ± 0.128 | 0.688 ± 0.082 | 0.443 ± 0.027 | 0.444 ± 0.071 |
| CNN + ECA, mean pool | 0.615 ± 0.019 | 0.493 ± 0.111 | 0.681 ± 0.081 | 0.458 ± 0.019 | 0.470 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 40.4 | 47.6 | 50.6 | 111.4 |
| CNN + ECA, mean pool | 43.4 | 44.6 | 51.6 | 110.4 |
