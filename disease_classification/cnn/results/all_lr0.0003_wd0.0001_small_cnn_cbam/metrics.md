# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.659 ± 0.028 | 0.597 ± 0.080 | 0.767 ± 0.069 | 0.822 ± 0.024 | 0.688 ± 0.047 |
| CNN + CBAM, mean pool | 0.660 ± 0.023 | 0.607 ± 0.045 | 0.754 ± 0.042 | 0.814 ± 0.021 | 0.694 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 380.6 | 256.4 | 84.2 | 276.8 |
| CNN + CBAM, mean pool | 386.6 | 250.4 | 88.8 | 272.2 |
