# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.658 ± 0.019 | 0.617 ± 0.065 | 0.732 ± 0.063 | 0.805 ± 0.022 | 0.696 ± 0.035 |
| CNN + CBAM, mean pool | 0.657 ± 0.013 | 0.614 ± 0.033 | 0.733 ± 0.046 | 0.803 ± 0.022 | 0.696 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 392.8 | 244.2 | 96.8 | 264.2 |
| CNN + CBAM, mean pool | 391.4 | 245.6 | 96.4 | 264.6 |
