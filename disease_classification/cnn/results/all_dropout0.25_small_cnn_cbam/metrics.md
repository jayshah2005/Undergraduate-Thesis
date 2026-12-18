# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.647 ± 0.019 | 0.575 ± 0.056 | 0.773 ± 0.059 | 0.819 ± 0.024 | 0.674 ± 0.032 |
| CNN + CBAM, mean pool | 0.641 ± 0.014 | 0.568 ± 0.024 | 0.770 ± 0.026 | 0.813 ± 0.015 | 0.669 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 366.4 | 270.6 | 82.0 | 279.0 |
| CNN + CBAM, mean pool | 361.8 | 275.2 | 83.2 | 277.8 |
