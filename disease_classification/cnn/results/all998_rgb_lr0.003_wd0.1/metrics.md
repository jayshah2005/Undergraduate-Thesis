# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.578 ± 0.020 | 0.855 ± 0.024 | 0.482 ± 0.033 | 0.364 ± 0.011 | 0.510 ± 0.009 |
| CNN, mean pool | 0.588 ± 0.017 | 0.841 ± 0.027 | 0.501 ± 0.032 | 0.368 ± 0.008 | 0.511 ± 0.005 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 219.0 | 37.0 | 384.0 | 358.0 |
| CNN, mean pool | 215.2 | 40.8 | 370.4 | 371.6 |
