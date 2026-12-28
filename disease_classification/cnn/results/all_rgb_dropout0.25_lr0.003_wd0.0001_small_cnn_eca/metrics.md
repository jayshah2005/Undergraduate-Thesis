# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.645 ± 0.016 | 0.596 ± 0.045 | 0.732 ± 0.048 | 0.798 ± 0.019 | 0.681 ± 0.024 |
| CNN + ECA, mean pool | 0.634 ± 0.011 | 0.566 ± 0.017 | 0.755 ± 0.010 | 0.803 ± 0.007 | 0.664 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 379.8 | 257.2 | 96.8 | 264.2 |
| CNN + ECA, mean pool | 360.8 | 276.2 | 88.6 | 272.4 |
