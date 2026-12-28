# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.638 ± 0.012 | 0.565 ± 0.025 | 0.768 ± 0.033 | 0.812 ± 0.018 | 0.666 ± 0.015 |
| small ResNet + ECA, mean pool | 0.635 ± 0.016 | 0.559 ± 0.036 | 0.769 ± 0.040 | 0.811 ± 0.021 | 0.661 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 359.6 | 277.4 | 83.6 | 277.4 |
| small ResNet + ECA, mean pool | 356.0 | 281.0 | 83.4 | 277.6 |
