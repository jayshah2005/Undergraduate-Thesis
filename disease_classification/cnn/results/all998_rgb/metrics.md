# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.597 ± 0.025 | 0.828 ± 0.019 | 0.517 ± 0.036 | 0.372 ± 0.015 | 0.514 ± 0.014 |
| CNN, mean pool | 0.608 ± 0.022 | 0.826 ± 0.036 | 0.533 ± 0.039 | 0.379 ± 0.012 | 0.519 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 212.0 | 44.0 | 358.2 | 383.8 |
| CNN, mean pool | 211.4 | 44.6 | 346.8 | 395.2 |
