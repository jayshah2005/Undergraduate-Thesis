# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.546 ± 0.028 | 0.425 ± 0.103 | 0.661 ± 0.088 | 0.545 ± 0.036 | 0.472 ± 0.071 |
| CNN + ECA, mean pool | 0.569 ± 0.016 | 0.513 ± 0.049 | 0.622 ± 0.054 | 0.565 ± 0.021 | 0.536 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 51.8 | 70.2 | 43.4 | 84.6 |
| CNN + ECA, mean pool | 62.6 | 59.4 | 48.4 | 79.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.637 ± 0.015 | 0.495 ± 0.134 | 0.714 ± 0.084 | 0.487 ± 0.021 | 0.481 ± 0.076 |
| CNN + ECA, mean pool | 0.645 ± 0.020 | 0.495 ± 0.075 | 0.726 ± 0.037 | 0.495 ± 0.030 | 0.494 ± 0.047 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 43.6 | 44.4 | 46.4 | 115.6 |
| CNN + ECA, mean pool | 43.6 | 44.4 | 44.4 | 117.6 |
