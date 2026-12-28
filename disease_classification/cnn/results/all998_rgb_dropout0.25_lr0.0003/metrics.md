# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.614 ± 0.015 | 0.884 ± 0.019 | 0.521 ± 0.025 | 0.390 ± 0.009 | 0.541 ± 0.007 |
| CNN, mean pool | 0.624 ± 0.016 | 0.853 ± 0.022 | 0.545 ± 0.025 | 0.393 ± 0.011 | 0.538 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 226.4 | 29.6 | 355.2 | 386.8 |
| CNN, mean pool | 218.4 | 37.6 | 337.4 | 404.6 |
