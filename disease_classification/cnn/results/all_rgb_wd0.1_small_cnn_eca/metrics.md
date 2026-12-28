# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.640 ± 0.023 | 0.578 ± 0.057 | 0.750 ± 0.040 | 0.804 ± 0.012 | 0.671 ± 0.036 |
| CNN + ECA, mean pool | 0.638 ± 0.015 | 0.575 ± 0.026 | 0.750 ± 0.011 | 0.802 ± 0.007 | 0.670 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 368.0 | 269.0 | 90.4 | 270.6 |
| CNN + ECA, mean pool | 366.4 | 270.6 | 90.4 | 270.6 |
