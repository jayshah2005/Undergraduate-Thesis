# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.656 ± 0.015 | 0.608 ± 0.026 | 0.742 ± 0.030 | 0.806 ± 0.016 | 0.693 ± 0.018 |
| CNN + ECA, mean pool | 0.664 ± 0.018 | 0.636 ± 0.058 | 0.714 ± 0.061 | 0.798 ± 0.022 | 0.706 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 387.0 | 250.0 | 93.2 | 267.8 |
| CNN + ECA, mean pool | 405.4 | 231.6 | 103.4 | 257.6 |
