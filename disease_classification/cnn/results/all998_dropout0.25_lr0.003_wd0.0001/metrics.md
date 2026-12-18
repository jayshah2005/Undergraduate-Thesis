# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.652 ± 0.023 | 0.808 ± 0.087 | 0.598 ± 0.055 | 0.410 ± 0.015 | 0.543 ± 0.021 |
| CNN, mean pool | 0.662 ± 0.022 | 0.778 ± 0.048 | 0.622 ± 0.024 | 0.415 ± 0.021 | 0.541 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 206.8 | 49.2 | 298.0 | 444.0 |
| CNN, mean pool | 199.2 | 56.8 | 280.8 | 461.2 |
