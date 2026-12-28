# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.633 ± 0.011 | 0.568 ± 0.037 | 0.746 ± 0.044 | 0.799 ± 0.018 | 0.663 ± 0.020 |
| CNN + ECA, mean pool | 0.639 ± 0.012 | 0.580 ± 0.025 | 0.743 ± 0.033 | 0.800 ± 0.017 | 0.672 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 362.0 | 275.0 | 91.6 | 269.4 |
| CNN + ECA, mean pool | 369.2 | 267.8 | 92.8 | 268.2 |
