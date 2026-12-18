# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.525 ± 0.066 | 0.600 ± 0.110 | 0.468 ± 0.160 | 0.467 ± 0.049 | 0.520 ± 0.049 |
| CNN + ECA, mean pool | 0.549 ± 0.060 | 0.488 ± 0.078 | 0.596 ± 0.139 | 0.486 ± 0.051 | 0.482 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 64.2 | 42.8 | 75.0 | 66.0 |
| CNN + ECA, mean pool | 52.2 | 54.8 | 57.0 | 84.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.527 ± 0.017 | 0.594 ± 0.141 | 0.448 ± 0.151 | 0.565 ± 0.018 | 0.571 ± 0.071 |
| CNN + ECA, mean pool | 0.494 ± 0.016 | 0.385 ± 0.142 | 0.623 ± 0.137 | 0.549 ± 0.013 | 0.440 ± 0.105 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 80.2 | 54.8 | 62.4 | 50.6 |
| CNN + ECA, mean pool | 52.0 | 83.0 | 42.6 | 70.4 |
