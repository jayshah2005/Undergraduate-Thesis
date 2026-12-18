# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.530 ± 0.067 | 0.564 ± 0.137 | 0.504 ± 0.191 | 0.477 ± 0.069 | 0.504 ± 0.054 |
| CNN, mean pool | 0.522 ± 0.070 | 0.550 ± 0.159 | 0.501 ± 0.229 | 0.468 ± 0.052 | 0.492 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 60.4 | 46.6 | 70.0 | 71.0 |
| CNN, mean pool | 58.8 | 48.2 | 70.4 | 70.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.492 ± 0.033 | 0.447 ± 0.161 | 0.545 ± 0.133 | 0.533 ± 0.033 | 0.476 ± 0.119 |
| CNN, mean pool | 0.499 ± 0.016 | 0.464 ± 0.139 | 0.542 ± 0.149 | 0.549 ± 0.020 | 0.493 ± 0.080 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 60.4 | 74.6 | 51.4 | 61.6 |
| CNN, mean pool | 62.6 | 72.4 | 51.8 | 61.2 |
