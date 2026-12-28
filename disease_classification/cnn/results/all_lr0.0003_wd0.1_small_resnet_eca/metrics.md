# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.650 ± 0.009 | 0.593 ± 0.012 | 0.751 ± 0.022 | 0.808 ± 0.013 | 0.684 ± 0.009 |
| small ResNet + ECA, mean pool | 0.658 ± 0.017 | 0.639 ± 0.038 | 0.693 ± 0.024 | 0.786 ± 0.007 | 0.704 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 378.0 | 259.0 | 90.0 | 271.0 |
| small ResNet + ECA, mean pool | 406.8 | 230.2 | 110.8 | 250.2 |
