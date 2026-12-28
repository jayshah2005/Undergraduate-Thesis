# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.655 ± 0.012 | 0.600 ± 0.020 | 0.752 ± 0.021 | 0.810 ± 0.012 | 0.690 ± 0.014 |
| CNN + CBAM, mean pool | 0.651 ± 0.007 | 0.598 ± 0.031 | 0.746 ± 0.043 | 0.807 ± 0.019 | 0.686 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 382.4 | 254.6 | 89.6 | 271.4 |
| CNN + CBAM, mean pool | 380.8 | 256.2 | 91.8 | 269.2 |
