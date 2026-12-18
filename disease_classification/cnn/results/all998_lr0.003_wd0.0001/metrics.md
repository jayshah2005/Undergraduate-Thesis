# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.637 ± 0.026 | 0.830 ± 0.045 | 0.571 ± 0.043 | 0.401 ± 0.019 | 0.540 ± 0.018 |
| CNN, mean pool | 0.622 ± 0.027 | 0.804 ± 0.057 | 0.559 ± 0.049 | 0.387 ± 0.017 | 0.522 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 212.6 | 43.4 | 318.4 | 423.6 |
| CNN, mean pool | 205.8 | 50.2 | 327.0 | 415.0 |
