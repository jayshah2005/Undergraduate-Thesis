# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.580 [0.548, 0.612] | 0.582 [0.541, 0.623] | 0.578 [0.531, 0.625] | 0.568 [0.537, 0.600] | 0.575 [0.544, 0.605] |
| small ResNet + CBAM, mean pool | 0.560 [0.528, 0.592] | 0.557 [0.525, 0.590] | 0.562 [0.508, 0.617] | 0.548 [0.515, 0.585] | 0.553 [0.523, 0.585] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 71 | 51 | 54 | 74 |
| small ResNet + CBAM, mean pool | 68 | 54 | 56 | 72 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.628 [0.584, 0.672] | 0.341 [0.261, 0.432] | 0.784 [0.735, 0.833] | 0.462 [0.371, 0.547] | 0.392 [0.306, 0.469] |
| small ResNet + CBAM, mean pool | 0.568 [0.524, 0.612] | 0.557 [0.477, 0.636] | 0.574 [0.525, 0.630] | 0.415 [0.368, 0.460] | 0.476 [0.420, 0.530] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 30 | 58 | 35 | 127 |
| small ResNet + CBAM, mean pool | 49 | 39 | 69 | 93 |
