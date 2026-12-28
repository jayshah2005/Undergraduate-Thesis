# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.580 ± 0.018 | 0.846 ± 0.056 | 0.488 ± 0.041 | 0.364 ± 0.006 | 0.508 ± 0.009 |
| CNN + ECA, mean pool | 0.579 ± 0.021 | 0.851 ± 0.018 | 0.485 ± 0.027 | 0.363 ± 0.013 | 0.509 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 216.6 | 39.4 | 379.6 | 362.4 |
| CNN + ECA, mean pool | 217.8 | 38.2 | 382.4 | 359.6 |
