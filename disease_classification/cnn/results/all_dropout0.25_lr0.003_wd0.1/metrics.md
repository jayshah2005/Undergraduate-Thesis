# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.648 ± 0.013 | 0.612 ± 0.035 | 0.711 ± 0.046 | 0.790 ± 0.021 | 0.689 ± 0.018 |
| CNN, mean pool | 0.635 ± 0.021 | 0.575 ± 0.045 | 0.741 ± 0.038 | 0.797 ± 0.017 | 0.667 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 390.0 | 247.0 | 104.2 | 256.8 |
| CNN, mean pool | 366.2 | 270.8 | 93.4 | 267.6 |
