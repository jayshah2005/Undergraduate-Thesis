# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.565 ± 0.151 | 0.323 ± 0.169 | 0.593 ± 0.187 | 0.082 ± 0.016 | 0.128 ± 0.030 |
| CNN + ECA, mean pool | 0.564 ± 0.086 | 0.277 ± 0.147 | 0.597 ± 0.111 | 0.070 ± 0.022 | 0.111 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 8.4 | 17.6 | 91.2 | 132.8 |
| CNN + ECA, mean pool | 7.2 | 18.8 | 90.2 | 133.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.456 ± 0.007 | 0.368 ± 0.032 | 0.655 ± 0.051 | 0.706 ± 0.013 | 0.483 ± 0.025 |
| CNN + ECA, mean pool | 0.463 ± 0.024 | 0.384 ± 0.047 | 0.642 ± 0.030 | 0.706 ± 0.009 | 0.496 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 63.6 | 109.4 | 26.6 | 50.4 |
| CNN + ECA, mean pool | 66.4 | 106.6 | 27.6 | 49.4 |
