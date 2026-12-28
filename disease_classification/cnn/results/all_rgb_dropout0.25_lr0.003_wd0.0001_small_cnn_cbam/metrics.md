# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.630 ± 0.016 | 0.549 ± 0.038 | 0.773 ± 0.032 | 0.811 ± 0.013 | 0.654 ± 0.025 |
| CNN + CBAM, mean pool | 0.633 ± 0.023 | 0.589 ± 0.059 | 0.712 ± 0.044 | 0.784 ± 0.009 | 0.671 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 349.8 | 287.2 | 82.0 | 279.0 |
| CNN + CBAM, mean pool | 375.0 | 262.0 | 104.0 | 257.0 |
