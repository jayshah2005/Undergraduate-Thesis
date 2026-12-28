# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.596 ± 0.022 | 0.865 ± 0.030 | 0.504 ± 0.037 | 0.376 ± 0.014 | 0.524 ± 0.012 |
| CNN + CBAM, mean pool | 0.605 ± 0.018 | 0.820 ± 0.027 | 0.531 ± 0.026 | 0.377 ± 0.013 | 0.516 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 221.4 | 34.6 | 368.4 | 373.6 |
| CNN + CBAM, mean pool | 210.0 | 46.0 | 347.8 | 394.2 |
