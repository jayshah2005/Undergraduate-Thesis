# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.551 ± 0.142 | 0.369 ± 0.197 | 0.572 ± 0.179 | 0.088 ± 0.020 | 0.139 ± 0.039 |
| CNN + ECA, mean pool | 0.590 ± 0.082 | 0.269 ± 0.133 | 0.627 ± 0.102 | 0.076 ± 0.021 | 0.117 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 9.6 | 16.4 | 95.8 | 128.2 |
| CNN + ECA, mean pool | 7.0 | 19.0 | 83.6 | 140.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.445 ± 0.024 | 0.335 ± 0.056 | 0.691 ± 0.049 | 0.709 ± 0.007 | 0.453 ± 0.055 |
| CNN + ECA, mean pool | 0.462 ± 0.018 | 0.378 ± 0.039 | 0.649 ± 0.046 | 0.708 ± 0.015 | 0.492 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 58.0 | 115.0 | 23.8 | 53.2 |
| CNN + ECA, mean pool | 65.4 | 107.6 | 27.0 | 50.0 |
