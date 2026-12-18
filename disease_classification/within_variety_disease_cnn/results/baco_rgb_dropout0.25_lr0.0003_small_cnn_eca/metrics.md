# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.473 ± 0.032 | 0.271 ± 0.163 | 0.626 ± 0.106 | 0.324 ± 0.100 | 0.288 ± 0.142 |
| CNN + ECA, mean pool | 0.453 ± 0.042 | 0.402 ± 0.157 | 0.492 ± 0.178 | 0.374 ± 0.031 | 0.376 ± 0.087 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 29.0 | 78.0 | 52.8 | 88.2 |
| CNN + ECA, mean pool | 43.0 | 64.0 | 71.6 | 69.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.490 ± 0.035 | 0.379 ± 0.131 | 0.621 ± 0.084 | 0.539 ± 0.028 | 0.439 ± 0.091 |
| CNN + ECA, mean pool | 0.502 ± 0.006 | 0.366 ± 0.084 | 0.665 ± 0.100 | 0.570 ± 0.019 | 0.440 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 51.2 | 83.8 | 42.8 | 70.2 |
| CNN + ECA, mean pool | 49.4 | 85.6 | 37.8 | 75.2 |
