# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.663 ± 0.018 | 0.602 ± 0.050 | 0.770 ± 0.039 | 0.823 ± 0.013 | 0.694 ± 0.029 |
| CNN + CBAM, mean pool | 0.650 ± 0.007 | 0.580 ± 0.025 | 0.775 ± 0.025 | 0.820 ± 0.010 | 0.679 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 383.6 | 253.4 | 83.2 | 277.8 |
| CNN + CBAM, mean pool | 369.2 | 267.8 | 81.4 | 279.6 |
