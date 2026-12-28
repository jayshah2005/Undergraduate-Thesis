# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.656 ± 0.012 | 0.605 ± 0.041 | 0.746 ± 0.040 | 0.809 ± 0.015 | 0.691 ± 0.022 |
| CNN + ECA, mean pool | 0.655 ± 0.010 | 0.614 ± 0.012 | 0.728 ± 0.022 | 0.799 ± 0.012 | 0.694 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 385.4 | 251.6 | 91.8 | 269.2 |
| CNN + ECA, mean pool | 390.8 | 246.2 | 98.2 | 262.8 |
