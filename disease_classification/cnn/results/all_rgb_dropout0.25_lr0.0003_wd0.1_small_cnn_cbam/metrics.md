# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.661 ± 0.010 | 0.599 ± 0.018 | 0.771 ± 0.023 | 0.822 ± 0.012 | 0.693 ± 0.012 |
| CNN + CBAM, mean pool | 0.659 ± 0.017 | 0.603 ± 0.031 | 0.756 ± 0.019 | 0.813 ± 0.010 | 0.693 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 381.6 | 255.4 | 82.8 | 278.2 |
| CNN + CBAM, mean pool | 384.4 | 252.6 | 88.2 | 272.8 |
