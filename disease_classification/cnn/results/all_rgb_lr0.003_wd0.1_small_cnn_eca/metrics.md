# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.638 ± 0.013 | 0.585 ± 0.032 | 0.733 ± 0.029 | 0.795 ± 0.011 | 0.673 ± 0.020 |
| CNN + ECA, mean pool | 0.646 ± 0.012 | 0.578 ± 0.023 | 0.766 ± 0.030 | 0.814 ± 0.016 | 0.675 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 372.6 | 264.4 | 96.4 | 264.6 |
| CNN + ECA, mean pool | 368.0 | 269.0 | 84.6 | 276.4 |
