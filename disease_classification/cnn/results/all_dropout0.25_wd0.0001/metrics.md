# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.654 ± 0.014 | 0.596 ± 0.035 | 0.757 ± 0.026 | 0.813 ± 0.010 | 0.687 ± 0.022 |
| CNN, mean pool | 0.649 ± 0.010 | 0.588 ± 0.053 | 0.756 ± 0.074 | 0.813 ± 0.032 | 0.681 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 379.4 | 257.6 | 87.6 | 273.4 |
| CNN, mean pool | 374.8 | 262.2 | 88.0 | 273.0 |
