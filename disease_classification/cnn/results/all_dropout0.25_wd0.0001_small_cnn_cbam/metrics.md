# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.644 ± 0.020 | 0.568 ± 0.067 | 0.777 ± 0.067 | 0.822 ± 0.029 | 0.669 ± 0.038 |
| CNN + CBAM, mean pool | 0.663 ± 0.009 | 0.625 ± 0.022 | 0.730 ± 0.021 | 0.803 ± 0.008 | 0.703 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 362.0 | 275.0 | 80.4 | 280.6 |
| CNN + CBAM, mean pool | 398.4 | 238.6 | 97.6 | 263.4 |
