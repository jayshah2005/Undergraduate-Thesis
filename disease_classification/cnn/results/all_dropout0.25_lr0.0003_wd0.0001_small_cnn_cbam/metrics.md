# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.658 ± 0.021 | 0.617 ± 0.041 | 0.729 ± 0.035 | 0.801 ± 0.016 | 0.696 ± 0.026 |
| CNN + CBAM, mean pool | 0.671 ± 0.020 | 0.653 ± 0.052 | 0.702 ± 0.041 | 0.795 ± 0.013 | 0.716 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 393.2 | 243.8 | 98.0 | 263.0 |
| CNN + CBAM, mean pool | 416.0 | 221.0 | 107.4 | 253.6 |
