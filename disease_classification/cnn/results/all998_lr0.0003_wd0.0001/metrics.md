# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.661 ± 0.017 | 0.829 ± 0.024 | 0.603 ± 0.027 | 0.419 ± 0.014 | 0.556 ± 0.013 |
| CNN, mean pool | 0.642 ± 0.015 | 0.804 ± 0.047 | 0.586 ± 0.020 | 0.401 ± 0.015 | 0.535 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 212.2 | 43.8 | 294.8 | 447.2 |
| CNN, mean pool | 205.8 | 50.2 | 307.2 | 434.8 |
