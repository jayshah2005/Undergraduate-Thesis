# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.647 ± 0.023 | 0.590 ± 0.024 | 0.748 ± 0.042 | 0.806 ± 0.028 | 0.681 ± 0.022 |
| CNN + ECA, mean pool | 0.647 ± 0.011 | 0.604 ± 0.042 | 0.723 ± 0.052 | 0.795 ± 0.020 | 0.685 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 375.6 | 261.4 | 90.8 | 270.2 |
| CNN + ECA, mean pool | 384.6 | 252.4 | 100.0 | 261.0 |
