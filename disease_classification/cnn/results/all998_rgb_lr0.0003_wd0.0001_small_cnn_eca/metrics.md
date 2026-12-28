# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.616 ± 0.026 | 0.848 ± 0.039 | 0.536 ± 0.048 | 0.387 ± 0.014 | 0.531 ± 0.008 |
| CNN + ECA, mean pool | 0.627 ± 0.023 | 0.862 ± 0.019 | 0.546 ± 0.034 | 0.396 ± 0.015 | 0.543 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 217.2 | 38.8 | 344.6 | 397.4 |
| CNN + ECA, mean pool | 220.6 | 35.4 | 337.0 | 405.0 |
