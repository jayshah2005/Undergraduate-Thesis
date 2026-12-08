# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.590 [0.570, 0.608] | 0.675 [0.635, 0.710] | 0.546 [0.521, 0.568] | 0.434 [0.416, 0.452] | 0.528 [0.504, 0.550] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 172 | 83 | 224 | 269 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.648 [0.629, 0.666] | 0.581 [0.559, 0.603] | 0.767 [0.740, 0.795] | 0.815 [0.796, 0.834] | 0.678 [0.659, 0.696] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 370 | 267 | 84 | 277 |
