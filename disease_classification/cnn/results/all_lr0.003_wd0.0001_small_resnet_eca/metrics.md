# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.646 ± 0.032 | 0.575 ± 0.072 | 0.770 ± 0.046 | 0.816 ± 0.014 | 0.672 ± 0.049 |
| small ResNet + ECA, mean pool | 0.649 ± 0.014 | 0.582 ± 0.022 | 0.768 ± 0.036 | 0.816 ± 0.021 | 0.679 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 366.4 | 270.6 | 83.0 | 278.0 |
| small ResNet + ECA, mean pool | 370.6 | 266.4 | 83.8 | 277.2 |
