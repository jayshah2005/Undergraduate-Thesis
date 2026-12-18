# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.663 ± 0.019 | 0.620 ± 0.065 | 0.739 ± 0.068 | 0.810 ± 0.025 | 0.700 ± 0.033 |
| CNN + CBAM, mean pool | 0.657 ± 0.025 | 0.627 ± 0.067 | 0.710 ± 0.053 | 0.794 ± 0.014 | 0.698 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 394.8 | 242.2 | 94.4 | 266.6 |
| CNN + CBAM, mean pool | 399.2 | 237.8 | 104.6 | 256.4 |
