# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.565 [0.532, 0.601] | 0.664 [0.617, 0.710] | 0.489 [0.447, 0.532] | 0.497 [0.469, 0.528] | 0.568 [0.534, 0.602] |
| small ResNet + CBAM, mean pool | 0.520 [0.480, 0.560] | 0.682 [0.626, 0.738] | 0.397 [0.340, 0.454] | 0.462 [0.431, 0.494] | 0.551 [0.513, 0.588] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 71 | 36 | 72 | 69 |
| small ResNet + CBAM, mean pool | 73 | 34 | 85 | 56 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.476 [0.431, 0.520] | 0.281 [0.222, 0.341] | 0.708 [0.637, 0.779] | 0.535 [0.457, 0.614] | 0.369 [0.305, 0.430] |
| small ResNet + CBAM, mean pool | 0.472 [0.427, 0.516] | 0.237 [0.178, 0.304] | 0.752 [0.690, 0.814] | 0.533 [0.441, 0.625] | 0.328 [0.255, 0.402] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 38 | 97 | 33 | 80 |
| small ResNet + CBAM, mean pool | 32 | 103 | 28 | 85 |
