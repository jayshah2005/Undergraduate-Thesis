# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.552 [0.528, 0.577] | 0.486 [0.467, 0.514] | 0.603 [0.560, 0.638] | 0.481 [0.455, 0.509] | 0.484 [0.464, 0.507] |
| small ResNet + CBAM, mean pool | 0.560 [0.516, 0.601] | 0.636 [0.579, 0.692] | 0.504 [0.440, 0.567] | 0.493 [0.454, 0.531] | 0.555 [0.514, 0.595] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 52 | 55 | 56 | 85 |
| small ResNet + CBAM, mean pool | 68 | 39 | 70 | 71 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.488 [0.444, 0.532] | 0.296 [0.237, 0.356] | 0.717 [0.646, 0.788] | 0.556 [0.476, 0.636] | 0.386 [0.323, 0.450] |
| small ResNet + CBAM, mean pool | 0.472 [0.431, 0.512] | 0.281 [0.230, 0.341] | 0.699 [0.646, 0.752] | 0.528 [0.457, 0.597] | 0.367 [0.306, 0.429] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 40 | 95 | 32 | 81 |
| small ResNet + CBAM, mean pool | 38 | 97 | 34 | 79 |
