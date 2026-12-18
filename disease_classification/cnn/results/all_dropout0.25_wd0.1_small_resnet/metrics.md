# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.653 ± 0.023 | 0.615 ± 0.044 | 0.719 ± 0.028 | 0.794 ± 0.013 | 0.693 ± 0.029 |
| small ResNet, mean pool | 0.650 ± 0.029 | 0.613 ± 0.089 | 0.715 ± 0.083 | 0.795 ± 0.028 | 0.688 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 391.8 | 245.2 | 101.4 | 259.6 |
| small ResNet, mean pool | 390.4 | 246.6 | 103.0 | 258.0 |
