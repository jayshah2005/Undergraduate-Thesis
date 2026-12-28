# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.643 ± 0.009 | 0.574 ± 0.029 | 0.766 ± 0.030 | 0.813 ± 0.013 | 0.672 ± 0.016 |
| CNN, mean pool | 0.640 ± 0.012 | 0.576 ± 0.033 | 0.755 ± 0.035 | 0.806 ± 0.015 | 0.671 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 365.4 | 271.6 | 84.6 | 276.4 |
| CNN, mean pool | 366.6 | 270.4 | 88.4 | 272.6 |
