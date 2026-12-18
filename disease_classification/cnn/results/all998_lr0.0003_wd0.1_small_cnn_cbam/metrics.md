# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.660 ± 0.014 | 0.820 ± 0.043 | 0.604 ± 0.021 | 0.417 ± 0.013 | 0.552 ± 0.018 |
| CNN + CBAM, mean pool | 0.659 ± 0.020 | 0.813 ± 0.078 | 0.605 ± 0.024 | 0.415 ± 0.021 | 0.549 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 209.8 | 46.2 | 293.6 | 448.4 |
| CNN + CBAM, mean pool | 208.2 | 47.8 | 293.0 | 449.0 |
