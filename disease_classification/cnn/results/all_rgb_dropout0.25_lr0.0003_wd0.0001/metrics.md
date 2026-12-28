# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.639 ± 0.008 | 0.563 ± 0.022 | 0.773 ± 0.021 | 0.814 ± 0.008 | 0.665 ± 0.013 |
| CNN, mean pool | 0.642 ± 0.013 | 0.571 ± 0.033 | 0.766 ± 0.027 | 0.812 ± 0.012 | 0.670 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 358.4 | 278.6 | 82.0 | 279.0 |
| CNN, mean pool | 363.8 | 273.2 | 84.4 | 276.6 |
