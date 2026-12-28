# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.625 ± 0.014 | 0.852 ± 0.046 | 0.547 ± 0.028 | 0.394 ± 0.010 | 0.538 ± 0.014 |
| CNN + ECA, mean pool | 0.630 ± 0.012 | 0.851 ± 0.028 | 0.554 ± 0.021 | 0.397 ± 0.009 | 0.541 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 218.0 | 38.0 | 335.8 | 406.2 |
| CNN + ECA, mean pool | 217.8 | 38.2 | 331.0 | 411.0 |
