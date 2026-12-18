# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.648 ± 0.015 | 0.578 ± 0.041 | 0.771 ± 0.037 | 0.817 ± 0.015 | 0.676 ± 0.024 |
| CNN, mean pool | 0.664 ± 0.007 | 0.633 ± 0.029 | 0.719 ± 0.035 | 0.799 ± 0.012 | 0.706 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 368.2 | 268.8 | 82.8 | 278.2 |
| CNN, mean pool | 403.2 | 233.8 | 101.6 | 259.4 |
