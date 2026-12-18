# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.567 ± 0.149 | 0.331 ± 0.184 | 0.595 ± 0.187 | 0.084 ± 0.016 | 0.131 ± 0.032 |
| CNN + ECA, mean pool | 0.560 ± 0.067 | 0.315 ± 0.117 | 0.588 ± 0.084 | 0.080 ± 0.020 | 0.127 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 8.6 | 17.4 | 90.8 | 133.2 |
| CNN + ECA, mean pool | 8.2 | 17.8 | 92.2 | 131.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.455 ± 0.008 | 0.372 ± 0.027 | 0.642 ± 0.037 | 0.700 ± 0.008 | 0.486 ± 0.021 |
| CNN + ECA, mean pool | 0.465 ± 0.026 | 0.386 ± 0.049 | 0.642 ± 0.030 | 0.707 ± 0.010 | 0.498 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 64.4 | 108.6 | 27.6 | 49.4 |
| CNN + ECA, mean pool | 66.8 | 106.2 | 27.6 | 49.4 |
