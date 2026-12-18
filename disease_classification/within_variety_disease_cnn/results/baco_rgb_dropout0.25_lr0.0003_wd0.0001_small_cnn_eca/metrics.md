# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.479 ± 0.036 | 0.267 ± 0.167 | 0.640 ± 0.132 | 0.329 ± 0.089 | 0.285 ± 0.146 |
| CNN + ECA, mean pool | 0.456 ± 0.041 | 0.406 ± 0.158 | 0.494 ± 0.176 | 0.376 ± 0.031 | 0.379 ± 0.088 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 28.6 | 78.4 | 50.8 | 90.2 |
| CNN + ECA, mean pool | 43.4 | 63.6 | 71.4 | 69.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.492 ± 0.033 | 0.384 ± 0.127 | 0.621 ± 0.084 | 0.543 ± 0.027 | 0.443 ± 0.087 |
| CNN + ECA, mean pool | 0.504 ± 0.009 | 0.379 ± 0.083 | 0.653 ± 0.101 | 0.570 ± 0.023 | 0.450 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 51.8 | 83.2 | 42.8 | 70.2 |
| CNN + ECA, mean pool | 51.2 | 83.8 | 39.2 | 73.8 |
