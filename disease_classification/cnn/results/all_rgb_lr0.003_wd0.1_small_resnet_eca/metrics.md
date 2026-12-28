# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.638 ± 0.008 | 0.589 ± 0.027 | 0.725 ± 0.037 | 0.792 ± 0.016 | 0.675 ± 0.014 |
| small ResNet + ECA, mean pool | 0.629 ± 0.013 | 0.548 ± 0.033 | 0.772 ± 0.035 | 0.810 ± 0.017 | 0.653 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 375.2 | 261.8 | 99.2 | 261.8 |
| small ResNet + ECA, mean pool | 349.0 | 288.0 | 82.2 | 278.8 |
