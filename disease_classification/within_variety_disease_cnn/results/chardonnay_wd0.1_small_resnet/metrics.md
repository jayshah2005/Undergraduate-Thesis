# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.544 [0.516, 0.572] | 0.598 [0.566, 0.631] | 0.492 [0.445, 0.539] | 0.529 [0.504, 0.556] | 0.562 [0.537, 0.587] |
| small ResNet, mean pool | 0.536 [0.504, 0.568] | 0.582 [0.549, 0.615] | 0.492 [0.438, 0.547] | 0.522 [0.493, 0.554] | 0.550 [0.522, 0.578] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 73 | 49 | 65 | 63 |
| small ResNet, mean pool | 71 | 51 | 65 | 63 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.572 [0.532, 0.612] | 0.500 [0.420, 0.580] | 0.611 [0.568, 0.654] | 0.411 [0.361, 0.459] | 0.451 [0.388, 0.507] |
| small ResNet, mean pool | 0.572 [0.524, 0.620] | 0.477 [0.398, 0.557] | 0.623 [0.568, 0.679] | 0.408 [0.354, 0.463] | 0.440 [0.378, 0.498] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 44 | 44 | 63 | 99 |
| small ResNet, mean pool | 42 | 46 | 61 | 101 |
