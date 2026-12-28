# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.645 ± 0.010 | 0.571 ± 0.023 | 0.777 ± 0.026 | 0.819 ± 0.014 | 0.672 ± 0.015 |
| small ResNet + CBAM, mean pool | 0.654 ± 0.007 | 0.617 ± 0.035 | 0.718 ± 0.047 | 0.795 ± 0.017 | 0.694 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 363.6 | 273.4 | 80.6 | 280.4 |
| small ResNet + CBAM, mean pool | 393.0 | 244.0 | 101.8 | 259.2 |
