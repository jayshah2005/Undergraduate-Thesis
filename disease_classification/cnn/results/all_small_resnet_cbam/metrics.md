# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.685 [0.665, 0.703] | 0.675 [0.651, 0.699] | 0.704 [0.673, 0.734] | 0.801 [0.784, 0.818] | 0.733 [0.714, 0.749] |
| small ResNet + CBAM, mean pool | 0.664 [0.646, 0.681] | 0.598 [0.575, 0.619] | 0.781 [0.753, 0.809] | 0.828 [0.809, 0.848] | 0.695 [0.675, 0.712] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 430 | 207 | 107 | 254 |
| small ResNet + CBAM, mean pool | 381 | 256 | 79 | 282 |
