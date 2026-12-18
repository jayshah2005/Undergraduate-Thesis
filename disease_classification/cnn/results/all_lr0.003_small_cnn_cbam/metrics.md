# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.639 ± 0.020 | 0.576 ± 0.066 | 0.752 ± 0.061 | 0.806 ± 0.021 | 0.669 ± 0.038 |
| CNN + CBAM, mean pool | 0.642 ± 0.029 | 0.590 ± 0.064 | 0.734 ± 0.048 | 0.797 ± 0.017 | 0.676 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 366.6 | 270.4 | 89.6 | 271.4 |
| CNN + CBAM, mean pool | 376.0 | 261.0 | 96.2 | 264.8 |
