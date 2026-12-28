# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.647 ± 0.016 | 0.588 ± 0.039 | 0.752 ± 0.031 | 0.808 ± 0.012 | 0.680 ± 0.023 |
| small ResNet + ECA, mean pool | 0.661 ± 0.014 | 0.629 ± 0.035 | 0.719 ± 0.029 | 0.798 ± 0.011 | 0.703 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 374.4 | 262.6 | 89.4 | 271.6 |
| small ResNet + ECA, mean pool | 400.4 | 236.6 | 101.4 | 259.6 |
