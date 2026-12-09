# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.648 [0.629, 0.667] | 0.576 [0.549, 0.601] | 0.776 [0.751, 0.801] | 0.819 [0.800, 0.837] | 0.676 [0.655, 0.697] |
| small ResNet + ECA, mean pool | 0.652 [0.634, 0.671] | 0.586 [0.560, 0.611] | 0.770 [0.745, 0.798] | 0.818 [0.800, 0.837] | 0.683 [0.663, 0.702] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 367 | 270 | 81 | 280 |
| small ResNet + ECA, mean pool | 373 | 264 | 83 | 278 |
