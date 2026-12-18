# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.647 ± 0.009 | 0.604 ± 0.024 | 0.724 ± 0.032 | 0.795 ± 0.014 | 0.686 ± 0.013 |
| CNN + CBAM, mean pool | 0.641 ± 0.020 | 0.587 ± 0.041 | 0.737 ± 0.023 | 0.798 ± 0.008 | 0.676 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 384.8 | 252.2 | 99.8 | 261.2 |
| CNN + CBAM, mean pool | 373.8 | 263.2 | 94.8 | 266.2 |
