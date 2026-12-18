# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.659 ± 0.024 | 0.833 ± 0.012 | 0.598 ± 0.028 | 0.418 ± 0.021 | 0.556 ± 0.021 |
| CNN, mean pool | 0.646 ± 0.012 | 0.766 ± 0.035 | 0.605 ± 0.015 | 0.401 ± 0.012 | 0.526 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 213.2 | 42.8 | 298.0 | 444.0 |
| CNN, mean pool | 196.2 | 59.8 | 293.4 | 448.6 |
