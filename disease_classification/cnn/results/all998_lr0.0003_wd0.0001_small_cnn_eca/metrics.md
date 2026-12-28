# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.672 ± 0.020 | 0.763 ± 0.046 | 0.640 ± 0.035 | 0.423 ± 0.018 | 0.544 ± 0.018 |
| CNN + ECA, mean pool | 0.658 ± 0.019 | 0.770 ± 0.045 | 0.620 ± 0.030 | 0.412 ± 0.016 | 0.536 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 195.4 | 60.6 | 267.0 | 475.0 |
| CNN + ECA, mean pool | 197.0 | 59.0 | 282.0 | 460.0 |
