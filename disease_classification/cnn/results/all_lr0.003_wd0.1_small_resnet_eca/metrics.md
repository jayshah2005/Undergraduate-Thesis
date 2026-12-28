# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.643 ± 0.018 | 0.584 ± 0.043 | 0.749 ± 0.042 | 0.805 ± 0.020 | 0.676 ± 0.026 |
| small ResNet + ECA, mean pool | 0.651 ± 0.021 | 0.591 ± 0.060 | 0.756 ± 0.054 | 0.812 ± 0.021 | 0.682 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 371.8 | 265.2 | 90.6 | 270.4 |
| small ResNet + ECA, mean pool | 376.6 | 260.4 | 88.2 | 272.8 |
