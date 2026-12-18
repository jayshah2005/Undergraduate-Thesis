# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.652 ± 0.012 | 0.585 ± 0.017 | 0.771 ± 0.040 | 0.819 ± 0.023 | 0.682 ± 0.011 |
| CNN + CBAM, mean pool | 0.662 ± 0.015 | 0.633 ± 0.042 | 0.713 ± 0.048 | 0.796 ± 0.018 | 0.704 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 372.6 | 264.4 | 82.8 | 278.2 |
| CNN + CBAM, mean pool | 403.0 | 234.0 | 103.6 | 257.4 |
