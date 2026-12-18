# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.502 ± 0.043 | 0.475 ± 0.175 | 0.523 ± 0.089 | 0.420 ± 0.067 | 0.440 ± 0.114 |
| CNN + CBAM, mean pool | 0.528 ± 0.048 | 0.462 ± 0.200 | 0.579 ± 0.127 | 0.447 ± 0.072 | 0.444 ± 0.116 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 50.8 | 56.2 | 67.2 | 73.8 |
| CNN + CBAM, mean pool | 49.4 | 57.6 | 59.4 | 81.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.510 ± 0.014 | 0.376 ± 0.135 | 0.671 ± 0.165 | 0.590 ± 0.043 | 0.444 ± 0.091 |
| CNN + CBAM, mean pool | 0.498 ± 0.017 | 0.373 ± 0.145 | 0.648 ± 0.170 | 0.573 ± 0.049 | 0.434 ± 0.103 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 50.8 | 84.2 | 37.2 | 75.8 |
| CNN + CBAM, mean pool | 50.4 | 84.6 | 39.8 | 73.2 |
