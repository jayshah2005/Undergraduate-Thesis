# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.654 ± 0.005 | 0.592 ± 0.012 | 0.761 ± 0.023 | 0.814 ± 0.012 | 0.686 ± 0.006 |
| small ResNet + CBAM, mean pool | 0.657 ± 0.012 | 0.620 ± 0.035 | 0.722 ± 0.033 | 0.798 ± 0.011 | 0.697 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 377.4 | 259.6 | 86.2 | 274.8 |
| small ResNet + CBAM, mean pool | 394.8 | 242.2 | 100.2 | 260.8 |
