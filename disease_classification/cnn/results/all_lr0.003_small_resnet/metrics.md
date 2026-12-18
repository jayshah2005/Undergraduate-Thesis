# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.634 ± 0.014 | 0.582 ± 0.035 | 0.726 ± 0.052 | 0.791 ± 0.025 | 0.670 ± 0.019 |
| small ResNet, mean pool | 0.646 ± 0.009 | 0.588 ± 0.028 | 0.750 ± 0.044 | 0.807 ± 0.022 | 0.680 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 370.8 | 266.2 | 99.0 | 262.0 |
| small ResNet, mean pool | 374.6 | 262.4 | 90.4 | 270.6 |
