# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.633 ± 0.020 | 0.559 ± 0.060 | 0.763 ± 0.051 | 0.808 ± 0.015 | 0.659 ± 0.034 |
| CNN + CBAM, mean pool | 0.652 ± 0.015 | 0.613 ± 0.043 | 0.721 ± 0.040 | 0.796 ± 0.013 | 0.691 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 356.4 | 280.6 | 85.6 | 275.4 |
| CNN + CBAM, mean pool | 390.2 | 246.8 | 100.6 | 260.4 |
