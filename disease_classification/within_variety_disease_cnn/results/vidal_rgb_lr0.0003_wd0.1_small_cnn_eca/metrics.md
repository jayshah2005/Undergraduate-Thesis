# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.563 ± 0.147 | 0.346 ± 0.184 | 0.588 ± 0.185 | 0.086 ± 0.019 | 0.135 ± 0.036 |
| CNN + ECA, mean pool | 0.562 ± 0.086 | 0.269 ± 0.149 | 0.596 ± 0.112 | 0.068 ± 0.021 | 0.107 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 9.0 | 17.0 | 92.2 | 131.8 |
| CNN + ECA, mean pool | 7.0 | 19.0 | 90.6 | 133.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.458 ± 0.009 | 0.370 ± 0.033 | 0.655 ± 0.051 | 0.707 ± 0.014 | 0.485 ± 0.025 |
| CNN + ECA, mean pool | 0.465 ± 0.025 | 0.383 ± 0.051 | 0.649 ± 0.038 | 0.710 ± 0.009 | 0.496 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 64.0 | 109.0 | 26.6 | 50.4 |
| CNN + ECA, mean pool | 66.2 | 106.8 | 27.0 | 50.0 |
