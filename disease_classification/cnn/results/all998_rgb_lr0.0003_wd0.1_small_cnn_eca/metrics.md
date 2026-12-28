# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.616 ± 0.024 | 0.852 ± 0.039 | 0.535 ± 0.045 | 0.388 ± 0.012 | 0.533 ± 0.006 |
| CNN + ECA, mean pool | 0.624 ± 0.022 | 0.858 ± 0.020 | 0.543 ± 0.036 | 0.394 ± 0.013 | 0.539 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 218.2 | 37.8 | 345.4 | 396.6 |
| CNN + ECA, mean pool | 219.6 | 36.4 | 339.2 | 402.8 |
