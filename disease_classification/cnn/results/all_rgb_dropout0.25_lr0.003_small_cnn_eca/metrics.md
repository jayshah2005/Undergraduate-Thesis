# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.636 ± 0.010 | 0.579 ± 0.041 | 0.736 ± 0.046 | 0.796 ± 0.017 | 0.669 ± 0.022 |
| CNN + ECA, mean pool | 0.643 ± 0.012 | 0.600 ± 0.029 | 0.720 ± 0.029 | 0.791 ± 0.012 | 0.682 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 368.8 | 268.2 | 95.2 | 265.8 |
| CNN + ECA, mean pool | 382.4 | 254.6 | 101.2 | 259.8 |
