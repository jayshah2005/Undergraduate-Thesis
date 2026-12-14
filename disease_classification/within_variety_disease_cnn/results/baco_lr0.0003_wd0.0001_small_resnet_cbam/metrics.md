# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.556 [0.528, 0.585] | 0.505 [0.477, 0.542] | 0.596 [0.553, 0.631] | 0.486 [0.458, 0.518] | 0.495 [0.470, 0.525] |
| small ResNet + CBAM, mean pool | 0.488 [0.452, 0.524] | 0.589 [0.533, 0.654] | 0.411 [0.369, 0.461] | 0.432 [0.401, 0.463] | 0.498 [0.460, 0.538] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 54 | 53 | 57 | 84 |
| small ResNet + CBAM, mean pool | 63 | 44 | 83 | 58 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.508 [0.464, 0.556] | 0.289 [0.230, 0.348] | 0.770 [0.699, 0.841] | 0.600 [0.515, 0.690] | 0.390 [0.317, 0.458] |
| small ResNet + CBAM, mean pool | 0.480 [0.431, 0.528] | 0.311 [0.244, 0.378] | 0.681 [0.611, 0.752] | 0.538 [0.459, 0.615] | 0.394 [0.322, 0.461] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 39 | 96 | 26 | 87 |
| small ResNet + CBAM, mean pool | 42 | 93 | 36 | 77 |
