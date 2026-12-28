# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.629 ± 0.007 | 0.800 ± 0.045 | 0.570 ± 0.022 | 0.391 ± 0.004 | 0.525 ± 0.012 |
| CNN + ECA, mean pool | 0.630 ± 0.019 | 0.820 ± 0.076 | 0.564 ± 0.037 | 0.394 ± 0.017 | 0.531 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 204.8 | 51.2 | 319.2 | 422.8 |
| CNN + ECA, mean pool | 209.8 | 46.2 | 323.2 | 418.8 |
