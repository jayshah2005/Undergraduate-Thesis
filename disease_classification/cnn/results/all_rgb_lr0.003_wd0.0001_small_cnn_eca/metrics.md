# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.632 ± 0.011 | 0.569 ± 0.024 | 0.744 ± 0.014 | 0.797 ± 0.004 | 0.664 ± 0.016 |
| CNN + ECA, mean pool | 0.645 ± 0.020 | 0.582 ± 0.043 | 0.756 ± 0.035 | 0.808 ± 0.014 | 0.676 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 362.4 | 274.6 | 92.4 | 268.6 |
| CNN + ECA, mean pool | 371.0 | 266.0 | 88.2 | 272.8 |
