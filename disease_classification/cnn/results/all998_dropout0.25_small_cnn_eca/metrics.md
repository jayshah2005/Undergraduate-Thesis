# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.651 ± 0.018 | 0.780 ± 0.058 | 0.606 ± 0.035 | 0.406 ± 0.014 | 0.534 ± 0.021 |
| CNN + ECA, mean pool | 0.627 ± 0.020 | 0.794 ± 0.034 | 0.570 ± 0.033 | 0.389 ± 0.013 | 0.522 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 199.8 | 56.2 | 292.2 | 449.8 |
| CNN + ECA, mean pool | 203.2 | 52.8 | 319.2 | 422.8 |
