# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.635 ± 0.024 | 0.572 ± 0.084 | 0.747 ± 0.084 | 0.803 ± 0.025 | 0.664 ± 0.043 |
| CNN + CBAM, mean pool | 0.631 ± 0.018 | 0.556 ± 0.047 | 0.763 ± 0.040 | 0.806 ± 0.014 | 0.657 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 364.2 | 272.8 | 91.2 | 269.8 |
| CNN + CBAM, mean pool | 354.4 | 282.6 | 85.6 | 275.4 |
