# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.638 ± 0.005 | 0.553 ± 0.008 | 0.788 ± 0.025 | 0.822 ± 0.015 | 0.661 ± 0.001 |
| small ResNet + ECA, mean pool | 0.639 ± 0.015 | 0.560 ± 0.022 | 0.778 ± 0.043 | 0.817 ± 0.026 | 0.665 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 352.0 | 285.0 | 76.6 | 284.4 |
| small ResNet + ECA, mean pool | 357.0 | 280.0 | 80.2 | 280.8 |
