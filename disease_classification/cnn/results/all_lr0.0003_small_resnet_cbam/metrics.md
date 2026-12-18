# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.668 ± 0.007 | 0.636 ± 0.021 | 0.722 ± 0.024 | 0.802 ± 0.010 | 0.709 ± 0.010 |
| small ResNet + CBAM, mean pool | 0.662 ± 0.014 | 0.623 ± 0.052 | 0.730 ± 0.056 | 0.804 ± 0.020 | 0.701 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 405.4 | 231.6 | 100.2 | 260.8 |
| small ResNet + CBAM, mean pool | 397.0 | 240.0 | 97.6 | 263.4 |
