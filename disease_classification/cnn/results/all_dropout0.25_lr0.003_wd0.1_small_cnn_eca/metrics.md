# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.654 ± 0.018 | 0.617 ± 0.049 | 0.718 ± 0.041 | 0.795 ± 0.013 | 0.694 ± 0.028 |
| CNN + ECA, mean pool | 0.653 ± 0.021 | 0.619 ± 0.059 | 0.714 ± 0.048 | 0.794 ± 0.013 | 0.693 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 393.2 | 243.8 | 101.8 | 259.2 |
| CNN + ECA, mean pool | 394.0 | 243.0 | 103.2 | 257.8 |
