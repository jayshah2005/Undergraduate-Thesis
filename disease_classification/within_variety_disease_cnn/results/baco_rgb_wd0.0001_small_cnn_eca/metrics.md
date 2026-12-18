# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.491 ± 0.080 | 0.321 ± 0.141 | 0.620 ± 0.058 | 0.381 ± 0.123 | 0.347 ± 0.132 |
| CNN + ECA, mean pool | 0.465 ± 0.056 | 0.368 ± 0.228 | 0.539 ± 0.250 | 0.379 ± 0.048 | 0.341 ± 0.143 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 34.4 | 72.6 | 53.6 | 87.4 |
| CNN + ECA, mean pool | 39.4 | 67.6 | 65.0 | 76.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.502 ± 0.018 | 0.412 ± 0.091 | 0.609 ± 0.105 | 0.559 ± 0.024 | 0.469 ± 0.056 |
| CNN + ECA, mean pool | 0.494 ± 0.022 | 0.323 ± 0.050 | 0.699 ± 0.049 | 0.562 ± 0.034 | 0.409 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 55.6 | 79.4 | 44.2 | 68.8 |
| CNN + ECA, mean pool | 43.6 | 91.4 | 34.0 | 79.0 |
