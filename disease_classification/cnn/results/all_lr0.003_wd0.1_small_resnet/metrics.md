# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.640 ± 0.018 | 0.589 ± 0.039 | 0.731 ± 0.033 | 0.795 ± 0.014 | 0.676 ± 0.025 |
| small ResNet, mean pool | 0.646 ± 0.013 | 0.588 ± 0.038 | 0.748 ± 0.043 | 0.805 ± 0.018 | 0.679 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 375.0 | 262.0 | 97.0 | 264.0 |
| small ResNet, mean pool | 374.4 | 262.6 | 91.0 | 270.0 |
