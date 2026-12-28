# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.595 ± 0.036 | 0.863 ± 0.071 | 0.502 ± 0.064 | 0.376 ± 0.019 | 0.522 ± 0.021 |
| CNN + CBAM, mean pool | 0.584 ± 0.018 | 0.864 ± 0.018 | 0.488 ± 0.030 | 0.368 ± 0.009 | 0.516 ± 0.007 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 221.0 | 35.0 | 369.2 | 372.8 |
| CNN + CBAM, mean pool | 221.2 | 34.8 | 380.2 | 361.8 |
