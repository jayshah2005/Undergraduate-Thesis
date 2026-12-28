# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.652 ± 0.005 | 0.794 ± 0.072 | 0.604 ± 0.022 | 0.408 ± 0.010 | 0.539 ± 0.024 |
| CNN + ECA, mean pool | 0.638 ± 0.015 | 0.788 ± 0.032 | 0.587 ± 0.022 | 0.397 ± 0.013 | 0.528 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 203.2 | 52.8 | 294.2 | 447.8 |
| CNN + ECA, mean pool | 201.8 | 54.2 | 306.8 | 435.2 |
