# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.636 ± 0.017 | 0.552 ± 0.026 | 0.783 ± 0.010 | 0.818 ± 0.010 | 0.659 ± 0.021 |
| small ResNet + CBAM, mean pool | 0.656 ± 0.009 | 0.622 ± 0.026 | 0.717 ± 0.022 | 0.795 ± 0.006 | 0.698 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 351.6 | 285.4 | 78.2 | 282.8 |
| small ResNet + CBAM, mean pool | 396.0 | 241.0 | 102.0 | 259.0 |
