# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.629 ± 0.033 | 0.554 ± 0.072 | 0.763 ± 0.044 | 0.806 ± 0.016 | 0.654 ± 0.052 |
| CNN + ECA, mean pool | 0.648 ± 0.018 | 0.604 ± 0.047 | 0.725 ± 0.056 | 0.796 ± 0.022 | 0.686 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 352.6 | 284.4 | 85.4 | 275.6 |
| CNN + ECA, mean pool | 385.0 | 252.0 | 99.4 | 261.6 |
