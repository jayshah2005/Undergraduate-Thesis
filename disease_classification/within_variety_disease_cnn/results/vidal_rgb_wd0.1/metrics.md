# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.484 ± 0.125 | 0.408 ± 0.123 | 0.493 ± 0.152 | 0.086 ± 0.012 | 0.140 ± 0.021 |
| CNN, mean pool | 0.553 ± 0.223 | 0.277 ± 0.218 | 0.585 ± 0.274 | 0.056 ± 0.034 | 0.091 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10.6 | 15.4 | 113.6 | 110.4 |
| CNN, mean pool | 7.2 | 18.8 | 93.0 | 131.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.470 ± 0.011 | 0.387 ± 0.030 | 0.655 ± 0.052 | 0.717 ± 0.018 | 0.502 ± 0.023 |
| CNN, mean pool | 0.465 ± 0.016 | 0.408 ± 0.037 | 0.592 ± 0.046 | 0.692 ± 0.012 | 0.513 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 67.0 | 106.0 | 26.6 | 50.4 |
| CNN, mean pool | 70.6 | 102.4 | 31.4 | 45.6 |
