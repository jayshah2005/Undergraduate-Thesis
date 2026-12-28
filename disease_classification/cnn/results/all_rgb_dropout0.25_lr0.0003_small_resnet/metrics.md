# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.642 ± 0.014 | 0.568 ± 0.034 | 0.771 ± 0.026 | 0.815 ± 0.011 | 0.669 ± 0.022 |
| small ResNet, mean pool | 0.636 ± 0.017 | 0.552 ± 0.033 | 0.786 ± 0.017 | 0.820 ± 0.009 | 0.659 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 362.0 | 275.0 | 82.6 | 278.4 |
| small ResNet, mean pool | 351.4 | 285.6 | 77.2 | 283.8 |
