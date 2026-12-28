# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.648 ± 0.013 | 0.579 ± 0.027 | 0.771 ± 0.020 | 0.817 ± 0.010 | 0.677 ± 0.018 |
| small ResNet + CBAM, mean pool | 0.657 ± 0.003 | 0.610 ± 0.012 | 0.739 ± 0.019 | 0.805 ± 0.009 | 0.694 ± 0.005 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 368.6 | 268.4 | 82.8 | 278.2 |
| small ResNet + CBAM, mean pool | 388.8 | 248.2 | 94.2 | 266.8 |
