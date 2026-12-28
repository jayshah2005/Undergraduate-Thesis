# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.651 ± 0.012 | 0.611 ± 0.034 | 0.722 ± 0.043 | 0.796 ± 0.017 | 0.690 ± 0.018 |
| small ResNet + ECA, mean pool | 0.650 ± 0.018 | 0.608 ± 0.039 | 0.724 ± 0.052 | 0.797 ± 0.026 | 0.689 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 389.0 | 248.0 | 100.4 | 260.6 |
| small ResNet + ECA, mean pool | 387.4 | 249.6 | 99.6 | 261.4 |
