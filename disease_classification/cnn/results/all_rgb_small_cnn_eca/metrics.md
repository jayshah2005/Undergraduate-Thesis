# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.642 ± 0.016 | 0.580 ± 0.040 | 0.752 ± 0.037 | 0.806 ± 0.016 | 0.674 ± 0.025 |
| CNN + ECA, mean pool | 0.637 ± 0.017 | 0.576 ± 0.027 | 0.746 ± 0.021 | 0.800 ± 0.013 | 0.669 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 369.6 | 267.4 | 89.6 | 271.4 |
| CNN + ECA, mean pool | 366.8 | 270.2 | 91.8 | 269.2 |
