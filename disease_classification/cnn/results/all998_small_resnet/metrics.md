# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.659 [0.643, 0.675] | 0.785 [0.754, 0.816] | 0.616 [0.598, 0.633] | 0.414 [0.399, 0.429] | 0.542 [0.523, 0.562] |
| small ResNet, mean pool | 0.654 [0.638, 0.669] | 0.801 [0.773, 0.828] | 0.604 [0.585, 0.621] | 0.411 [0.397, 0.425] | 0.543 [0.527, 0.559] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 201 | 55 | 285 | 457 |
| small ResNet, mean pool | 205 | 51 | 294 | 448 |
