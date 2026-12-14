# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.564 [0.532, 0.592] | 0.549 [0.508, 0.590] | 0.578 [0.531, 0.625] | 0.554 [0.521, 0.586] | 0.551 [0.517, 0.583] |
| small ResNet + CBAM, mean pool | 0.584 [0.552, 0.616] | 0.582 [0.541, 0.623] | 0.586 [0.539, 0.633] | 0.573 [0.540, 0.607] | 0.577 [0.545, 0.611] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 67 | 55 | 54 | 74 |
| small ResNet + CBAM, mean pool | 71 | 51 | 53 | 75 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.616 [0.568, 0.664] | 0.420 [0.341, 0.500] | 0.722 [0.667, 0.778] | 0.451 [0.382, 0.524] | 0.435 [0.361, 0.503] |
| small ResNet + CBAM, mean pool | 0.564 [0.516, 0.612] | 0.375 [0.284, 0.466] | 0.667 [0.611, 0.728] | 0.379 [0.310, 0.447] | 0.377 [0.299, 0.448] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 37 | 51 | 45 | 117 |
| small ResNet + CBAM, mean pool | 33 | 55 | 54 | 108 |
