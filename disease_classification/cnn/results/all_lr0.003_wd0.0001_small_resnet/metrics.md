# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.571 [0.551, 0.591] | 0.710 [0.678, 0.741] | 0.499 [0.471, 0.525] | 0.423 [0.407, 0.440] | 0.530 [0.511, 0.549] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 181 | 74 | 247 | 246 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.659 [0.640, 0.677] | 0.578 [0.554, 0.601] | 0.803 [0.776, 0.831] | 0.838 [0.819, 0.859] | 0.684 [0.664, 0.703] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 368 | 269 | 71 | 290 |
