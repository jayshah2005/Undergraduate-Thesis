# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.649 ± 0.019 | 0.595 ± 0.041 | 0.746 ± 0.033 | 0.805 ± 0.015 | 0.683 ± 0.026 |
| CNN + ECA, mean pool | 0.641 ± 0.028 | 0.592 ± 0.038 | 0.727 ± 0.039 | 0.793 ± 0.026 | 0.678 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 378.8 | 258.2 | 91.8 | 269.2 |
| CNN + ECA, mean pool | 377.2 | 259.8 | 98.4 | 262.6 |
