# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.554 ± 0.148 | 0.285 ± 0.160 | 0.586 ± 0.179 | 0.071 ± 0.025 | 0.111 ± 0.045 |
| CNN + ECA, mean pool | 0.482 ± 0.108 | 0.392 ± 0.120 | 0.493 ± 0.134 | 0.082 ± 0.009 | 0.134 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 7.4 | 18.6 | 92.8 | 131.2 |
| CNN + ECA, mean pool | 10.2 | 15.8 | 113.6 | 110.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.484 ± 0.032 | 0.430 ± 0.048 | 0.605 ± 0.057 | 0.710 ± 0.030 | 0.535 ± 0.042 |
| CNN + ECA, mean pool | 0.462 ± 0.014 | 0.395 ± 0.025 | 0.613 ± 0.017 | 0.696 ± 0.009 | 0.504 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 74.4 | 98.6 | 30.4 | 46.6 |
| CNN + ECA, mean pool | 68.4 | 104.6 | 29.8 | 47.2 |
