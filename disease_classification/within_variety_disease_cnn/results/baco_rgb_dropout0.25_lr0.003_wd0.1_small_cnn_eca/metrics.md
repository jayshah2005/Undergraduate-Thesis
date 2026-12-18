# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.485 ± 0.052 | 0.368 ± 0.162 | 0.573 ± 0.177 | 0.391 ± 0.054 | 0.367 ± 0.108 |
| CNN + ECA, mean pool | 0.560 ± 0.034 | 0.473 ± 0.077 | 0.626 ± 0.082 | 0.491 ± 0.040 | 0.479 ± 0.047 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 39.4 | 67.6 | 60.2 | 80.8 |
| CNN + ECA, mean pool | 50.6 | 56.4 | 52.8 | 88.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.501 ± 0.012 | 0.357 ± 0.047 | 0.673 ± 0.062 | 0.568 ± 0.024 | 0.436 ± 0.034 |
| CNN + ECA, mean pool | 0.500 ± 0.014 | 0.296 ± 0.054 | 0.743 ± 0.078 | 0.585 ± 0.036 | 0.390 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 48.2 | 86.8 | 37.0 | 76.0 |
| CNN + ECA, mean pool | 40.0 | 95.0 | 29.0 | 84.0 |
