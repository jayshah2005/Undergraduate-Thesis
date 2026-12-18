# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.632 ± 0.016 | 0.795 ± 0.062 | 0.576 ± 0.037 | 0.393 ± 0.010 | 0.525 ± 0.017 |
| CNN + CBAM, mean pool | 0.636 ± 0.016 | 0.801 ± 0.064 | 0.580 ± 0.016 | 0.396 ± 0.018 | 0.530 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 203.4 | 52.6 | 314.8 | 427.2 |
| CNN + CBAM, mean pool | 205.0 | 51.0 | 311.8 | 430.2 |
