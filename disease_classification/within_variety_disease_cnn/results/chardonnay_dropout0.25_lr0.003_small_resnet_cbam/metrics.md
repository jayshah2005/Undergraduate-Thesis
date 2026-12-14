# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.548 [0.516, 0.576] | 0.607 [0.574, 0.631] | 0.492 [0.445, 0.539] | 0.532 [0.504, 0.561] | 0.567 [0.538, 0.591] |
| small ResNet + CBAM, mean pool | 0.556 [0.532, 0.584] | 0.656 [0.631, 0.680] | 0.461 [0.414, 0.508] | 0.537 [0.516, 0.562] | 0.590 [0.570, 0.613] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 74 | 48 | 65 | 63 |
| small ResNet + CBAM, mean pool | 80 | 42 | 69 | 59 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.556 [0.508, 0.600] | 0.500 [0.420, 0.580] | 0.586 [0.531, 0.642] | 0.396 [0.343, 0.446] | 0.442 [0.379, 0.500] |
| small ResNet + CBAM, mean pool | 0.624 [0.576, 0.672] | 0.409 [0.318, 0.500] | 0.741 [0.685, 0.796] | 0.462 [0.385, 0.539] | 0.434 [0.352, 0.508] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 44 | 44 | 67 | 95 |
| small ResNet + CBAM, mean pool | 36 | 52 | 42 | 120 |
