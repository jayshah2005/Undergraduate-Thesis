# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.410 ± 0.071 | 0.415 ± 0.157 | 0.410 ± 0.097 | 0.073 ± 0.017 | 0.124 ± 0.031 |
| CNN + ECA, mean pool | 0.490 ± 0.123 | 0.377 ± 0.137 | 0.504 ± 0.152 | 0.080 ± 0.016 | 0.130 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 10.8 | 15.2 | 132.2 | 91.8 |
| CNN + ECA, mean pool | 9.8 | 16.2 | 111.2 | 112.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.460 ± 0.012 | 0.391 ± 0.031 | 0.616 ± 0.035 | 0.696 ± 0.007 | 0.500 ± 0.025 |
| CNN + ECA, mean pool | 0.461 ± 0.012 | 0.377 ± 0.016 | 0.649 ± 0.069 | 0.709 ± 0.033 | 0.492 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 67.6 | 105.4 | 29.6 | 47.4 |
| CNN + ECA, mean pool | 65.2 | 107.8 | 27.0 | 50.0 |
