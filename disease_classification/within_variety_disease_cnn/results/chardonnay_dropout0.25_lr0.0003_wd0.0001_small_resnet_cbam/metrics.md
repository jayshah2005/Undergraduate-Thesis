# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.524 [0.500, 0.544] | 0.664 [0.648, 0.689] | 0.391 [0.352, 0.422] | 0.509 [0.491, 0.526] | 0.577 [0.561, 0.595] |
| small ResNet + CBAM, mean pool | 0.560 [0.528, 0.592] | 0.541 [0.508, 0.582] | 0.578 [0.523, 0.625] | 0.550 [0.516, 0.585] | 0.545 [0.514, 0.576] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 81 | 41 | 78 | 50 |
| small ResNet + CBAM, mean pool | 66 | 56 | 54 | 74 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.644 [0.600, 0.688] | 0.330 [0.250, 0.409] | 0.815 [0.765, 0.864] | 0.492 [0.400, 0.583] | 0.395 [0.309, 0.476] |
| small ResNet + CBAM, mean pool | 0.544 [0.496, 0.592] | 0.534 [0.454, 0.614] | 0.549 [0.488, 0.611] | 0.392 [0.342, 0.441] | 0.452 [0.391, 0.509] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 29 | 59 | 30 | 132 |
| small ResNet + CBAM, mean pool | 47 | 41 | 73 | 89 |
