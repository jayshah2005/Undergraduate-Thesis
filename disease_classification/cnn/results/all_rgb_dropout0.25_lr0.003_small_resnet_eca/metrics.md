# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.649 ± 0.012 | 0.590 ± 0.036 | 0.753 ± 0.042 | 0.810 ± 0.019 | 0.682 ± 0.020 |
| small ResNet + ECA, mean pool | 0.653 ± 0.010 | 0.595 ± 0.017 | 0.753 ± 0.008 | 0.810 ± 0.005 | 0.686 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 376.0 | 261.0 | 89.0 | 272.0 |
| small ResNet + ECA, mean pool | 379.2 | 257.8 | 89.0 | 272.0 |
