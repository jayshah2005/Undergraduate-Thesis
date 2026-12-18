# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.666 ± 0.017 | 0.629 ± 0.060 | 0.730 ± 0.059 | 0.806 ± 0.021 | 0.705 ± 0.031 |
| CNN + CBAM, mean pool | 0.648 ± 0.016 | 0.604 ± 0.043 | 0.727 ± 0.063 | 0.798 ± 0.028 | 0.686 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 400.6 | 236.4 | 97.4 | 263.6 |
| CNN + CBAM, mean pool | 384.6 | 252.4 | 98.4 | 262.6 |
