# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.638 ± 0.017 | 0.581 ± 0.039 | 0.740 ± 0.050 | 0.799 ± 0.023 | 0.671 ± 0.023 |
| CNN + ECA, mean pool | 0.640 ± 0.012 | 0.581 ± 0.025 | 0.743 ± 0.027 | 0.800 ± 0.013 | 0.673 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 369.8 | 267.2 | 93.8 | 267.2 |
| CNN + ECA, mean pool | 370.4 | 266.6 | 92.6 | 268.4 |
