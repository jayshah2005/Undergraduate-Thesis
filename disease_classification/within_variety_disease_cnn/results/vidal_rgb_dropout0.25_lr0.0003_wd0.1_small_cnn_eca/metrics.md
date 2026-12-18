# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.550 ± 0.141 | 0.369 ± 0.197 | 0.571 ± 0.179 | 0.088 ± 0.020 | 0.139 ± 0.039 |
| CNN + ECA, mean pool | 0.562 ± 0.080 | 0.277 ± 0.137 | 0.595 ± 0.099 | 0.072 ± 0.023 | 0.113 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 9.6 | 16.4 | 96.0 | 128.0 |
| CNN + ECA, mean pool | 7.2 | 18.8 | 90.8 | 133.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.447 ± 0.030 | 0.349 ± 0.072 | 0.668 ± 0.065 | 0.702 ± 0.009 | 0.463 ± 0.067 |
| CNN + ECA, mean pool | 0.466 ± 0.016 | 0.383 ± 0.038 | 0.655 ± 0.057 | 0.714 ± 0.019 | 0.497 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 60.4 | 112.6 | 25.6 | 51.4 |
| CNN + ECA, mean pool | 66.2 | 106.8 | 26.6 | 50.4 |
