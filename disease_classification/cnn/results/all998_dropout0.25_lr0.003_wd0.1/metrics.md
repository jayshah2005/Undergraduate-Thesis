# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.624 ± 0.048 | 0.795 ± 0.077 | 0.565 ± 0.087 | 0.390 ± 0.028 | 0.521 ± 0.019 |
| CNN, mean pool | 0.648 ± 0.022 | 0.773 ± 0.027 | 0.605 ± 0.031 | 0.404 ± 0.018 | 0.530 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 203.6 | 52.4 | 322.4 | 419.6 |
| CNN, mean pool | 198.0 | 58.0 | 292.8 | 449.2 |
