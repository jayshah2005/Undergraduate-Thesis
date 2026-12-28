# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.628 ± 0.015 | 0.531 ± 0.026 | 0.798 ± 0.017 | 0.823 ± 0.011 | 0.645 ± 0.020 |
| small ResNet + ECA, mean pool | 0.630 ± 0.009 | 0.548 ± 0.025 | 0.776 ± 0.042 | 0.813 ± 0.022 | 0.654 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 338.4 | 298.6 | 73.0 | 288.0 |
| small ResNet + ECA, mean pool | 349.0 | 288.0 | 80.8 | 280.2 |
