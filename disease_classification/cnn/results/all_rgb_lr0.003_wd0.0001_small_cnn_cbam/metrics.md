# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.627 ± 0.015 | 0.562 ± 0.041 | 0.742 ± 0.036 | 0.794 ± 0.012 | 0.658 ± 0.025 |
| CNN + CBAM, mean pool | 0.636 ± 0.013 | 0.573 ± 0.027 | 0.748 ± 0.043 | 0.801 ± 0.022 | 0.668 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 358.2 | 278.8 | 93.2 | 267.8 |
| CNN + CBAM, mean pool | 365.0 | 272.0 | 91.0 | 270.0 |
