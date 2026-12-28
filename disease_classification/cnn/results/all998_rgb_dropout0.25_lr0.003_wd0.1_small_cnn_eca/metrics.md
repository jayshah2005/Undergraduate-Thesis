# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.596 ± 0.017 | 0.838 ± 0.038 | 0.512 ± 0.035 | 0.373 ± 0.007 | 0.515 ± 0.003 |
| CNN + ECA, mean pool | 0.600 ± 0.016 | 0.852 ± 0.029 | 0.512 ± 0.031 | 0.376 ± 0.008 | 0.522 ± 0.006 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 214.6 | 41.4 | 362.0 | 380.0 |
| CNN + ECA, mean pool | 218.2 | 37.8 | 361.8 | 380.2 |
