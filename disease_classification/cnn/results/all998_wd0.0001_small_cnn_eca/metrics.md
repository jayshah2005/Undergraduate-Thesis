# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.630 ± 0.022 | 0.761 ± 0.057 | 0.585 ± 0.048 | 0.388 ± 0.011 | 0.513 ± 0.009 |
| CNN + ECA, mean pool | 0.651 ± 0.018 | 0.814 ± 0.061 | 0.595 ± 0.033 | 0.409 ± 0.014 | 0.544 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 194.8 | 61.2 | 308.2 | 433.8 |
| CNN + ECA, mean pool | 208.4 | 47.6 | 300.8 | 441.2 |
