# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.633 ± 0.025 | 0.563 ± 0.053 | 0.757 ± 0.038 | 0.804 ± 0.017 | 0.661 ± 0.035 |
| small ResNet + ECA, mean pool | 0.662 ± 0.012 | 0.630 ± 0.036 | 0.717 ± 0.053 | 0.798 ± 0.022 | 0.704 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 358.8 | 278.2 | 87.6 | 273.4 |
| small ResNet + ECA, mean pool | 401.6 | 235.4 | 102.2 | 258.8 |
