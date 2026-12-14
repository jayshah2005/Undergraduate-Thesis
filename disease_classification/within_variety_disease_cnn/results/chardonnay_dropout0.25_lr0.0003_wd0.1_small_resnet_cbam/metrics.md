# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.536 [0.516, 0.552] | 0.664 [0.648, 0.689] | 0.414 [0.383, 0.438] | 0.519 [0.503, 0.533] | 0.583 [0.568, 0.600] |
| small ResNet + CBAM, mean pool | 0.560 [0.528, 0.592] | 0.549 [0.516, 0.582] | 0.570 [0.516, 0.625] | 0.549 [0.516, 0.585] | 0.549 [0.520, 0.581] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 81 | 41 | 75 | 53 |
| small ResNet + CBAM, mean pool | 67 | 55 | 55 | 73 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.620 [0.576, 0.664] | 0.352 [0.273, 0.432] | 0.765 [0.716, 0.815] | 0.449 [0.365, 0.530] | 0.395 [0.313, 0.471] |
| small ResNet + CBAM, mean pool | 0.584 [0.532, 0.636] | 0.489 [0.398, 0.568] | 0.636 [0.574, 0.698] | 0.422 [0.361, 0.485] | 0.453 [0.383, 0.517] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 31 | 57 | 38 | 124 |
| small ResNet + CBAM, mean pool | 43 | 45 | 59 | 103 |
