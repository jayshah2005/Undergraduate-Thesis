# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.652 ± 0.020 | 0.586 ± 0.047 | 0.767 ± 0.032 | 0.817 ± 0.011 | 0.682 ± 0.029 |
| CNN + CBAM, mean pool | 0.651 ± 0.016 | 0.577 ± 0.034 | 0.782 ± 0.021 | 0.824 ± 0.008 | 0.678 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 373.6 | 263.4 | 84.0 | 277.0 |
| CNN + CBAM, mean pool | 367.4 | 269.6 | 78.8 | 282.2 |
