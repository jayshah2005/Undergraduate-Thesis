# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.632 ± 0.019 | 0.569 ± 0.055 | 0.744 ± 0.048 | 0.798 ± 0.015 | 0.663 ± 0.033 |
| CNN + CBAM, mean pool | 0.642 ± 0.016 | 0.580 ± 0.034 | 0.752 ± 0.038 | 0.806 ± 0.019 | 0.674 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 362.6 | 274.4 | 92.4 | 268.6 |
| CNN + CBAM, mean pool | 369.6 | 267.4 | 89.4 | 271.6 |
