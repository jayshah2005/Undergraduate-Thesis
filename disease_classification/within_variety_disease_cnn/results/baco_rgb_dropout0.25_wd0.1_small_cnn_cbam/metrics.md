# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.502 ± 0.050 | 0.518 ± 0.153 | 0.491 ± 0.097 | 0.430 ± 0.060 | 0.466 ± 0.094 |
| CNN + CBAM, mean pool | 0.514 ± 0.066 | 0.587 ± 0.263 | 0.458 ± 0.152 | 0.424 ± 0.119 | 0.484 ± 0.185 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 55.4 | 51.6 | 71.8 | 69.2 |
| CNN + CBAM, mean pool | 62.8 | 44.2 | 76.4 | 64.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.506 ± 0.020 | 0.384 ± 0.103 | 0.653 ± 0.090 | 0.569 ± 0.024 | 0.452 ± 0.077 |
| CNN + CBAM, mean pool | 0.476 ± 0.027 | 0.317 ± 0.115 | 0.665 ± 0.083 | 0.520 ± 0.048 | 0.387 ± 0.109 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 51.8 | 83.2 | 39.2 | 73.8 |
| CNN + CBAM, mean pool | 42.8 | 92.2 | 37.8 | 75.2 |
