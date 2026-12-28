# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.655 ± 0.016 | 0.593 ± 0.047 | 0.763 ± 0.041 | 0.817 ± 0.014 | 0.686 ± 0.026 |
| CNN + CBAM, mean pool | 0.660 ± 0.017 | 0.594 ± 0.051 | 0.775 ± 0.045 | 0.825 ± 0.018 | 0.689 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 377.8 | 259.2 | 85.4 | 275.6 |
| CNN + CBAM, mean pool | 378.6 | 258.4 | 81.4 | 279.6 |
