# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.641 ± 0.017 | 0.577 ± 0.035 | 0.756 ± 0.040 | 0.807 ± 0.020 | 0.672 ± 0.023 |
| CNN, mean pool | 0.660 ± 0.014 | 0.617 ± 0.046 | 0.735 ± 0.049 | 0.806 ± 0.021 | 0.698 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 367.4 | 269.6 | 88.2 | 272.8 |
| CNN, mean pool | 393.2 | 243.8 | 95.8 | 265.2 |
