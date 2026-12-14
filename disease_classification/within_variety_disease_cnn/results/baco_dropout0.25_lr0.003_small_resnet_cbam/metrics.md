# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.597 [0.577, 0.617] | 0.551 [0.514, 0.598] | 0.631 [0.610, 0.645] | 0.532 [0.509, 0.554] | 0.541 [0.509, 0.574] |
| small ResNet + CBAM, mean pool | 0.573 [0.544, 0.601] | 0.598 [0.551, 0.645] | 0.553 [0.518, 0.589] | 0.504 [0.477, 0.532] | 0.547 [0.515, 0.580] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 59 | 48 | 52 | 89 |
| small ResNet + CBAM, mean pool | 64 | 43 | 63 | 78 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.516 [0.476, 0.556] | 0.385 [0.326, 0.444] | 0.673 [0.619, 0.717] | 0.584 [0.529, 0.635] | 0.464 [0.406, 0.517] |
| small ResNet + CBAM, mean pool | 0.500 [0.452, 0.548] | 0.489 [0.422, 0.556] | 0.513 [0.442, 0.575] | 0.545 [0.496, 0.593] | 0.516 [0.458, 0.568] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 52 | 83 | 37 | 76 |
| small ResNet + CBAM, mean pool | 66 | 69 | 55 | 58 |
