# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.647 ± 0.019 | 0.763 ± 0.053 | 0.608 ± 0.033 | 0.402 ± 0.015 | 0.526 ± 0.021 |
| CNN + CBAM, mean pool | 0.649 ± 0.028 | 0.805 ± 0.091 | 0.596 ± 0.065 | 0.408 ± 0.017 | 0.540 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 195.4 | 60.6 | 291.2 | 450.8 |
| CNN + CBAM, mean pool | 206.0 | 50.0 | 300.0 | 442.0 |
