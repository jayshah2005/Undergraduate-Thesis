# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.642 ± 0.018 | 0.579 ± 0.052 | 0.755 ± 0.043 | 0.807 ± 0.014 | 0.673 ± 0.030 |
| CNN + CBAM, mean pool | 0.635 ± 0.017 | 0.571 ± 0.050 | 0.749 ± 0.044 | 0.802 ± 0.013 | 0.665 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 368.8 | 268.2 | 88.6 | 272.4 |
| CNN + CBAM, mean pool | 363.6 | 273.4 | 90.6 | 270.4 |
