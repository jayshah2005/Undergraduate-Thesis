# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.627 ± 0.021 | 0.544 ± 0.050 | 0.774 ± 0.042 | 0.810 ± 0.019 | 0.650 ± 0.032 |
| small ResNet + CBAM, mean pool | 0.652 ± 0.015 | 0.615 ± 0.051 | 0.719 ± 0.052 | 0.795 ± 0.018 | 0.692 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 346.8 | 290.2 | 81.6 | 279.4 |
| small ResNet + CBAM, mean pool | 391.6 | 245.4 | 101.6 | 259.4 |
