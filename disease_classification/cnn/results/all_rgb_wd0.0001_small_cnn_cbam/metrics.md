# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.647 ± 0.016 | 0.594 ± 0.036 | 0.741 ± 0.038 | 0.803 ± 0.017 | 0.682 ± 0.022 |
| CNN + CBAM, mean pool | 0.655 ± 0.026 | 0.611 ± 0.044 | 0.733 ± 0.034 | 0.802 ± 0.020 | 0.693 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 378.4 | 258.6 | 93.4 | 267.6 |
| CNN + CBAM, mean pool | 389.4 | 247.6 | 96.4 | 264.6 |
