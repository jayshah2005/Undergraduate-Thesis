# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.545 ± 0.065 | 0.508 ± 0.155 | 0.573 ± 0.154 | 0.478 ± 0.061 | 0.484 ± 0.087 |
| CNN + ECA, mean pool | 0.571 ± 0.009 | 0.579 ± 0.137 | 0.565 ± 0.096 | 0.502 ± 0.010 | 0.532 ± 0.060 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 54.4 | 52.6 | 60.2 | 80.8 |
| CNN + ECA, mean pool | 62.0 | 45.0 | 61.4 | 79.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.500 ± 0.038 | 0.527 ± 0.232 | 0.467 ± 0.242 | 0.544 ± 0.027 | 0.510 ± 0.147 |
| CNN + ECA, mean pool | 0.510 ± 0.031 | 0.444 ± 0.176 | 0.588 ± 0.142 | 0.559 ± 0.013 | 0.482 ± 0.110 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 71.2 | 63.8 | 60.2 | 52.8 |
| CNN + ECA, mean pool | 60.0 | 75.0 | 46.6 | 66.4 |
