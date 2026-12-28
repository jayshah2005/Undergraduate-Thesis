# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.572 ± 0.019 | 0.878 ± 0.038 | 0.467 ± 0.038 | 0.363 ± 0.008 | 0.513 ± 0.005 |
| CNN + ECA, mean pool | 0.594 ± 0.023 | 0.831 ± 0.034 | 0.512 ± 0.029 | 0.370 ± 0.016 | 0.512 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 224.8 | 31.2 | 395.6 | 346.4 |
| CNN + ECA, mean pool | 212.8 | 43.2 | 362.4 | 379.6 |
