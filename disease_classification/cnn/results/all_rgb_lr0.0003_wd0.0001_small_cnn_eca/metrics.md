# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.650 ± 0.019 | 0.588 ± 0.035 | 0.758 ± 0.020 | 0.811 ± 0.012 | 0.682 ± 0.024 |
| CNN + ECA, mean pool | 0.643 ± 0.021 | 0.578 ± 0.057 | 0.757 ± 0.048 | 0.809 ± 0.016 | 0.673 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 374.8 | 262.2 | 87.2 | 273.8 |
| CNN + ECA, mean pool | 368.4 | 268.6 | 87.8 | 273.2 |
