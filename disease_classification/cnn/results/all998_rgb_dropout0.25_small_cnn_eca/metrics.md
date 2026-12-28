# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.595 ± 0.022 | 0.830 ± 0.037 | 0.513 ± 0.032 | 0.371 ± 0.015 | 0.513 ± 0.018 |
| CNN + ECA, mean pool | 0.610 ± 0.018 | 0.841 ± 0.023 | 0.530 ± 0.022 | 0.382 ± 0.014 | 0.525 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 212.6 | 43.4 | 361.0 | 381.0 |
| CNN + ECA, mean pool | 215.2 | 40.8 | 348.6 | 393.4 |
