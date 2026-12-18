# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.548 ± 0.023 | 0.444 ± 0.067 | 0.647 ± 0.082 | 0.548 ± 0.036 | 0.488 ± 0.036 |
| CNN + ECA, mean pool | 0.554 ± 0.020 | 0.464 ± 0.049 | 0.639 ± 0.079 | 0.554 ± 0.029 | 0.503 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 54.2 | 67.8 | 45.2 | 82.8 |
| CNN + ECA, mean pool | 56.6 | 65.4 | 46.2 | 81.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.633 ± 0.018 | 0.495 ± 0.131 | 0.707 ± 0.079 | 0.479 ± 0.023 | 0.480 ± 0.075 |
| CNN + ECA, mean pool | 0.628 ± 0.036 | 0.520 ± 0.070 | 0.686 ± 0.082 | 0.479 ± 0.042 | 0.495 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 43.6 | 44.4 | 47.4 | 114.6 |
| CNN + ECA, mean pool | 45.8 | 42.2 | 50.8 | 111.2 |
