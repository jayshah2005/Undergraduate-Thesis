# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.490 ± 0.088 | 0.469 ± 0.183 | 0.493 ± 0.118 | 0.093 ± 0.023 | 0.155 ± 0.044 |
| CNN + CBAM, mean pool | 0.561 ± 0.102 | 0.262 ± 0.187 | 0.596 ± 0.130 | 0.064 ± 0.034 | 0.101 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 12.2 | 13.8 | 113.6 | 110.4 |
| CNN + CBAM, mean pool | 6.8 | 19.2 | 90.6 | 133.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.467 ± 0.052 | 0.372 ± 0.115 | 0.681 ± 0.121 | 0.727 ± 0.043 | 0.484 ± 0.095 |
| CNN + CBAM, mean pool | 0.468 ± 0.052 | 0.383 ± 0.087 | 0.660 ± 0.054 | 0.714 ± 0.032 | 0.495 ± 0.077 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 64.4 | 108.6 | 24.6 | 52.4 |
| CNN + CBAM, mean pool | 66.2 | 106.8 | 26.2 | 50.8 |
