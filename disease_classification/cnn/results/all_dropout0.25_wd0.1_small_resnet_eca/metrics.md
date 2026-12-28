# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.657 ± 0.023 | 0.625 ± 0.060 | 0.715 ± 0.044 | 0.795 ± 0.011 | 0.698 ± 0.036 |
| small ResNet + ECA, mean pool | 0.658 ± 0.008 | 0.602 ± 0.029 | 0.758 ± 0.039 | 0.815 ± 0.018 | 0.692 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 398.0 | 239.0 | 103.0 | 258.0 |
| small ResNet + ECA, mean pool | 383.2 | 253.8 | 87.4 | 273.6 |
