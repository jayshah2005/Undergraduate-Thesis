# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.519 ± 0.070 | 0.438 ± 0.132 | 0.529 ± 0.089 | 0.097 ± 0.017 | 0.158 ± 0.030 |
| CNN + CBAM, mean pool | 0.538 ± 0.088 | 0.362 ± 0.132 | 0.558 ± 0.103 | 0.087 ± 0.024 | 0.139 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 11.4 | 14.6 | 105.6 | 118.4 |
| CNN + CBAM, mean pool | 9.4 | 16.6 | 99.0 | 125.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.470 ± 0.061 | 0.364 ± 0.105 | 0.706 ± 0.056 | 0.732 ± 0.031 | 0.481 ± 0.094 |
| CNN + CBAM, mean pool | 0.484 ± 0.038 | 0.397 ± 0.047 | 0.681 ± 0.091 | 0.738 ± 0.052 | 0.514 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 63.0 | 110.0 | 22.6 | 54.4 |
| CNN + CBAM, mean pool | 68.6 | 104.4 | 24.6 | 52.4 |
