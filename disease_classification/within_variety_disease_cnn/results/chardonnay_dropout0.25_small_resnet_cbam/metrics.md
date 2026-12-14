# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.544 [0.512, 0.572] | 0.500 [0.467, 0.533] | 0.586 [0.539, 0.633] | 0.535 [0.500, 0.566] | 0.517 [0.487, 0.545] |
| small ResNet + CBAM, mean pool | 0.556 [0.528, 0.580] | 0.492 [0.459, 0.525] | 0.617 [0.570, 0.656] | 0.550 [0.518, 0.581] | 0.519 [0.493, 0.547] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 61 | 61 | 53 | 75 |
| small ResNet + CBAM, mean pool | 60 | 62 | 49 | 79 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.644 [0.596, 0.692] | 0.455 [0.364, 0.545] | 0.747 [0.691, 0.809] | 0.494 [0.418, 0.569] | 0.473 [0.393, 0.544] |
| small ResNet + CBAM, mean pool | 0.576 [0.528, 0.624] | 0.364 [0.273, 0.443] | 0.691 [0.636, 0.753] | 0.390 [0.318, 0.463] | 0.376 [0.298, 0.448] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 40 | 48 | 41 | 121 |
| small ResNet + CBAM, mean pool | 32 | 56 | 50 | 112 |
