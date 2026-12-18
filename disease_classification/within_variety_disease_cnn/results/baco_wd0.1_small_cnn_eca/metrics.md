# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.539 ± 0.038 | 0.507 ± 0.079 | 0.563 ± 0.120 | 0.473 ± 0.032 | 0.485 ± 0.028 |
| CNN + ECA, mean pool | 0.535 ± 0.055 | 0.593 ± 0.183 | 0.492 ± 0.230 | 0.480 ± 0.033 | 0.516 ± 0.050 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 54.2 | 52.8 | 61.6 | 79.4 |
| CNN + ECA, mean pool | 63.4 | 43.6 | 71.6 | 69.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.510 ± 0.039 | 0.455 ± 0.188 | 0.577 ± 0.170 | 0.564 ± 0.039 | 0.488 ± 0.103 |
| CNN + ECA, mean pool | 0.490 ± 0.017 | 0.400 ± 0.085 | 0.596 ± 0.097 | 0.544 ± 0.021 | 0.456 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 61.4 | 73.6 | 47.8 | 65.2 |
| CNN + ECA, mean pool | 54.0 | 81.0 | 45.6 | 67.4 |
