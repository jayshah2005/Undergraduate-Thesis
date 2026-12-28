# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.634 ± 0.020 | 0.798 ± 0.026 | 0.578 ± 0.024 | 0.395 ± 0.017 | 0.529 ± 0.019 |
| CNN + ECA, mean pool | 0.660 ± 0.011 | 0.752 ± 0.025 | 0.628 ± 0.015 | 0.411 ± 0.011 | 0.531 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 204.4 | 51.6 | 313.2 | 428.8 |
| CNN + ECA, mean pool | 192.6 | 63.4 | 276.2 | 465.8 |
