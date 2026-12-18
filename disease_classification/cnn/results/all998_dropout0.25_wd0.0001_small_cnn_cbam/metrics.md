# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.639 ± 0.021 | 0.827 ± 0.040 | 0.574 ± 0.037 | 0.402 ± 0.014 | 0.540 ± 0.014 |
| CNN + CBAM, mean pool | 0.637 ± 0.014 | 0.805 ± 0.063 | 0.578 ± 0.011 | 0.397 ± 0.017 | 0.532 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 211.6 | 44.4 | 316.0 | 426.0 |
| CNN + CBAM, mean pool | 206.2 | 49.8 | 312.8 | 429.2 |
