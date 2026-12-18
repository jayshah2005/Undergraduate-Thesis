# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.644 ± 0.014 | 0.844 ± 0.010 | 0.576 ± 0.019 | 0.407 ± 0.011 | 0.549 ± 0.010 |
| CNN, mean pool | 0.637 ± 0.025 | 0.795 ± 0.059 | 0.583 ± 0.046 | 0.397 ± 0.018 | 0.529 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 216.0 | 40.0 | 314.8 | 427.2 |
| CNN, mean pool | 203.6 | 52.4 | 309.6 | 432.4 |
