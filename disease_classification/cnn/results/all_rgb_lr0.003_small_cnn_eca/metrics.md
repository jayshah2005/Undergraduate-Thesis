# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.630 ± 0.016 | 0.559 ± 0.045 | 0.756 ± 0.042 | 0.803 ± 0.018 | 0.657 ± 0.028 |
| CNN + ECA, mean pool | 0.646 ± 0.009 | 0.596 ± 0.029 | 0.735 ± 0.039 | 0.800 ± 0.017 | 0.682 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 355.8 | 281.2 | 88.2 | 272.8 |
| CNN + ECA, mean pool | 379.6 | 257.4 | 95.6 | 265.4 |
