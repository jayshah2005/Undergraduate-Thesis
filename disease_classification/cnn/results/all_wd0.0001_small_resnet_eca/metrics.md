# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.651 ± 0.018 | 0.626 ± 0.054 | 0.696 ± 0.054 | 0.785 ± 0.017 | 0.695 ± 0.029 |
| small ResNet + ECA, mean pool | 0.662 ± 0.007 | 0.608 ± 0.047 | 0.757 ± 0.071 | 0.818 ± 0.031 | 0.696 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 398.6 | 238.4 | 109.8 | 251.2 |
| small ResNet + ECA, mean pool | 387.4 | 249.6 | 87.8 | 273.2 |
