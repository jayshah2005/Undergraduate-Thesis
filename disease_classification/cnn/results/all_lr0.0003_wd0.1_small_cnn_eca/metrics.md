# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.656 ± 0.013 | 0.619 ± 0.039 | 0.723 ± 0.037 | 0.798 ± 0.012 | 0.696 ± 0.021 |
| CNN + ECA, mean pool | 0.665 ± 0.015 | 0.635 ± 0.061 | 0.720 ± 0.072 | 0.803 ± 0.029 | 0.706 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 394.0 | 243.0 | 100.0 | 261.0 |
| CNN + ECA, mean pool | 404.2 | 232.8 | 101.2 | 259.8 |
