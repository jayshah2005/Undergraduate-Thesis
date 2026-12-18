# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.659 ± 0.023 | 0.657 ± 0.053 | 0.661 ± 0.034 | 0.774 ± 0.008 | 0.710 ± 0.030 |
| CNN, mean pool | 0.654 ± 0.008 | 0.616 ± 0.012 | 0.720 ± 0.013 | 0.795 ± 0.008 | 0.694 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 418.4 | 218.6 | 122.2 | 238.8 |
| CNN, mean pool | 392.4 | 244.6 | 101.2 | 259.8 |
