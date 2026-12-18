# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.668 ± 0.022 | 0.613 ± 0.061 | 0.764 ± 0.054 | 0.823 ± 0.021 | 0.700 ± 0.034 |
| CNN + CBAM, mean pool | 0.663 ± 0.014 | 0.632 ± 0.043 | 0.716 ± 0.045 | 0.798 ± 0.016 | 0.705 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 390.4 | 246.6 | 85.2 | 275.8 |
| CNN + CBAM, mean pool | 402.8 | 234.2 | 102.4 | 258.6 |
