# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.650 ± 0.018 | 0.573 ± 0.033 | 0.787 ± 0.012 | 0.826 ± 0.005 | 0.676 ± 0.024 |
| CNN + CBAM, mean pool | 0.648 ± 0.012 | 0.578 ± 0.022 | 0.771 ± 0.013 | 0.817 ± 0.007 | 0.677 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 364.8 | 272.2 | 77.0 | 284.0 |
| CNN + CBAM, mean pool | 368.4 | 268.6 | 82.8 | 278.2 |
