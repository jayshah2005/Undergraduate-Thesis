# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.658 ± 0.017 | 0.617 ± 0.036 | 0.732 ± 0.055 | 0.804 ± 0.027 | 0.697 ± 0.020 |
| CNN, mean pool | 0.649 ± 0.010 | 0.606 ± 0.022 | 0.726 ± 0.037 | 0.797 ± 0.018 | 0.688 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 392.8 | 244.2 | 96.8 | 264.2 |
| CNN, mean pool | 386.0 | 251.0 | 98.8 | 262.2 |
