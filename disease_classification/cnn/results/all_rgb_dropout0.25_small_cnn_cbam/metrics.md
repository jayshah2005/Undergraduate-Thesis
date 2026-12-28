# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.656 ± 0.015 | 0.610 ± 0.030 | 0.738 ± 0.016 | 0.804 ± 0.006 | 0.693 ± 0.020 |
| CNN + CBAM, mean pool | 0.649 ± 0.010 | 0.580 ± 0.028 | 0.772 ± 0.040 | 0.819 ± 0.022 | 0.678 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 388.4 | 248.6 | 94.6 | 266.4 |
| CNN + CBAM, mean pool | 369.4 | 267.6 | 82.2 | 278.8 |
