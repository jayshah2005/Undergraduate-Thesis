# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.656 ± 0.016 | 0.601 ± 0.026 | 0.752 ± 0.015 | 0.810 ± 0.010 | 0.690 ± 0.019 |
| CNN + ECA, mean pool | 0.668 ± 0.017 | 0.638 ± 0.023 | 0.721 ± 0.028 | 0.802 ± 0.016 | 0.710 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 383.0 | 254.0 | 89.6 | 271.4 |
| CNN + ECA, mean pool | 406.4 | 230.6 | 100.6 | 260.4 |
