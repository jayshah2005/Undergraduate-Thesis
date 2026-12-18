# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.642 ± 0.028 | 0.821 ± 0.052 | 0.581 ± 0.048 | 0.404 ± 0.021 | 0.541 ± 0.021 |
| CNN + CBAM, mean pool | 0.660 ± 0.015 | 0.755 ± 0.053 | 0.627 ± 0.028 | 0.412 ± 0.015 | 0.532 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 210.2 | 45.8 | 311.2 | 430.8 |
| CNN + CBAM, mean pool | 193.4 | 62.6 | 276.6 | 465.4 |
