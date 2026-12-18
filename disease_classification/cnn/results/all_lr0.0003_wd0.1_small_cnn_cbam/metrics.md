# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.673 ± 0.024 | 0.637 ± 0.059 | 0.736 ± 0.041 | 0.811 ± 0.012 | 0.712 ± 0.033 |
| CNN + CBAM, mean pool | 0.659 ± 0.010 | 0.619 ± 0.046 | 0.729 ± 0.063 | 0.803 ± 0.028 | 0.698 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 406.0 | 231.0 | 95.2 | 265.8 |
| CNN + CBAM, mean pool | 394.2 | 242.8 | 97.8 | 263.2 |
