# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.648 [0.629, 0.667] | 0.589 [0.564, 0.614] | 0.753 [0.729, 0.778] | 0.808 [0.791, 0.826] | 0.681 [0.660, 0.701] |
| small ResNet, mean pool | 0.648 [0.628, 0.667] | 0.589 [0.564, 0.614] | 0.753 [0.726, 0.784] | 0.808 [0.788, 0.829] | 0.681 [0.659, 0.701] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 375 | 262 | 89 | 272 |
| small ResNet, mean pool | 375 | 262 | 89 | 272 |
